import adsk.core, adsk.fusion, os, subprocess, traceback

DEFAULT_DIR = "~/Downloads/AutodeskFusion"
CMD_ID = "Export3mfCmd"
PANEL_ID = "SolidMakePanel"
ICON_DIR = os.path.dirname(__file__)

handlers = []


def run(context):
    app = adsk.core.Application.get()
    ui = app.userInterface
    try:
        cmd_defs = ui.commandDefinitions
        cmd_def = cmd_defs.itemById(CMD_ID)
        if cmd_def:
            cmd_def.deleteMe()

        cmd_def = cmd_defs.addButtonDefinition(
            CMD_ID,
            "Export 3MF",
            "Exports each top-level component as a separate .3mf file ready for 3D printing.\n\nFiles are saved to a chosen output directory and optionally opened in Bambu Studio. Uses high mesh refinement for accurate prints.",
            ICON_DIR,
        )

        on_created = CommandCreatedHandler()
        cmd_def.commandCreated.add(on_created)
        handlers.append(on_created)

        panel = ui.allToolbarPanels.itemById(PANEL_ID)
        if panel:
            panel.controls.addCommand(cmd_def)
    except:
        ui.messageBox(traceback.format_exc())


def stop(context):
    app = adsk.core.Application.get()
    ui = app.userInterface
    try:
        panel = ui.allToolbarPanels.itemById(PANEL_ID)
        if panel:
            ctrl = panel.controls.itemById(CMD_ID)
            if ctrl:
                ctrl.deleteMe()

        cmd_def = ui.commandDefinitions.itemById(CMD_ID)
        if cmd_def:
            cmd_def.deleteMe()

        handlers.clear()
    except:
        ui.messageBox(traceback.format_exc())


class CommandCreatedHandler(adsk.core.CommandCreatedEventHandler):
    def notify(self, args):
        app = adsk.core.Application.get()
        ui = app.userInterface
        try:
            cmd = args.command
            inputs = cmd.commandInputs

            inputs.addStringValueInput("output_dir", "Output directory", DEFAULT_DIR)
            inputs.addBoolValueInput("open_after", "Open after export", True, "", True)

            on_execute = CommandExecuteHandler()
            cmd.execute.add(on_execute)
            handlers.append(on_execute)

            on_destroy = CommandDestroyHandler()
            cmd.destroy.add(on_destroy)
            handlers.append(on_destroy)
        except:
            ui.messageBox(traceback.format_exc())


class CommandExecuteHandler(adsk.core.CommandEventHandler):
    def notify(self, args):
        app = adsk.core.Application.get()
        ui = app.userInterface
        try:
            inputs = args.firingEvent.sender.commandInputs
            output_dir = os.path.expanduser(inputs.itemById("output_dir").value.strip())
            open_after = inputs.itemById("open_after").value

            design = adsk.fusion.Design.cast(app.activeProduct)
            root = design.rootComponent
            project = app.activeDocument.name.replace(" ", "_")
            export_mgr = design.exportManager

            os.makedirs(output_dir, exist_ok=True)

            exported_files = []
            failed = []

            for occ in root.occurrences:
                if not occ.isVisible:
                    continue
                comp = occ.component
                name = comp.name.replace(" ", "_")
                path = os.path.join(output_dir, f"{project}-{name}.3mf")
                try:
                    options = export_mgr.createC3MFExportOptions(occ, path)
                    options.meshRefinement = adsk.fusion.MeshRefinementSettings.MeshRefinementHigh
                    export_mgr.execute(options)
                    exported_files.append(path)
                except Exception as e:
                    failed.append(f"{comp.name}: {e}")

            if not exported_files:
                ui.messageBox("No components to export.")
                return

            if open_after:
                subprocess.Popen(["open"] + exported_files)

            msg = f"✅ [{project}] Exported {len(exported_files)} components → {output_dir}"
            
            if failed:
                msg += f"\n\n⚠️ Failed:\n" + "\n".join(failed)
            ui.messageBox(msg)
        except:
            ui.messageBox(traceback.format_exc())


class CommandDestroyHandler(adsk.core.CommandEventHandler):
    def notify(self, args):
        pass
