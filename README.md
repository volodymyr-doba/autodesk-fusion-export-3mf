# Export 3MF

An Autodesk Fusion add-in that exports each visible top-level component as a separate `.3mf` file, ready for 3D printing.

## Features

- Exports every visible top-level occurrence as an individual `.3mf` file
- High mesh refinement for accurate prints
- Configurable output directory
- Optionally opens exported files in the default `.3mf`-associated application

## Installation

1. Clone or download this repository into your Fusion add-ins folder:
   - **macOS:** `~/Library/Application Support/Autodesk/Autodesk Fusion/API/AddIns/`
2. In Fusion, press **Shift+S** to open Scripts and Add-Ins
3. Go to the **Add-Ins** tab, click **+**, and select the `Export3mf` folder
4. Click **Run** — the button appears under **Utilities → Make → Export 3MF**

To load automatically on startup, check **Run on Startup** in the Add-Ins dialog.

## Usage

1. Click **Export 3MF** in the **Utilities → Make** panel
2. Set the output directory (defaults to `~/Downloads/AutodeskFusion`)
3. Check **Open after export** to open the files immediately in your default slicer
4. Click **OK**

Files are named `{document}-{component}.3mf`.

## Requirements

- Autodesk Fusion (macOS)
- A `.3mf`-compatible slicer (optional, for open after export)
