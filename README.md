
### Installation

1. Copy the `MasterBOM_HTML` folder into your Fusion 360 scripts location, or keep it here.
2. Open Fusion 360.
3. Go to **Utilities → Scripts and Add-Ins** (`Shift + S`).
4. Click the **+** button → **Script or add-in from device**.
5. Select the **MasterBOM_HTML** folder (select the folder, not the `.py` file).
6. Click Open.

The script will now appear in your Scripts list as **MasterBOM_HTML**.

**Tip**: You can enable "Run on Startup" if desired.

### How to Use

1. Open your assembly in Fusion 360.
2. Go to **Utilities → Scripts and Add-Ins**.
3. Select **MasterBOM_HTML** and click **Run**.
4. Files will be generated in:
   - `~/Documents/MasterBOM_Output/`

**For best performance**:
- Before running, right-click your root component in the browser → **Properties** → **Physical** tab → Click **Calculate**.

### Output Files

- **`MasterBOM_*.html`** → Interactive browser with hierarchy tree + filterable table
- **`MasterBOM_*.csv`** → Clean spreadsheet version (Part Number, Name, Qty, Material, Level, etc.)

### Filters (in HTML)
- Search by Part Number or Part Name
- Toggle individual nesting levels
- "Leaf Nodes Only" checkbox

### Maintenance

To update the script:
1. Edit `MasterBOM_HTML.py`
2. Save the file
3. In Fusion Scripts window: right-click **MasterBOM_HTML** → **Reload**

### Deploy / Test Workflow

If you want to test the latest project code directly in Fusion without manually copying files:

1. Run `./deploy-test.sh` from this project root.
   - This backs up the existing Fusion add-in folder at:
     `~/Library/Application Support/Autodesk/Autodesk Fusion 360/API/Scripts/MasterBOM_HTML`
   - The backup is saved as:
     `~/Library/Application Support/Autodesk/Autodesk Fusion 360/API/Scripts/MasterBOM_HTML.bak`
   - Then it copies the current project folder into Fusion's scripts directory.
2. Open Fusion 360 and run `MasterBOM_HTML` from Scripts and Add-Ins.
3. If the deployed version fails or you want to revert, run `./restore.sh`.
   - This removes the deployed folder and restores the last backup.

### Notes
- Leaf nodes in the tree are styled in blue with a dot (some browsers still show a small arrow — cosmetic only).
- Multi-body components (e.g. welded frames) are supported as single entries with total mass.

---

**Created**: April 2026  
**Purpose**: Personal Master BOM tool for clean, reliable BOM generation from Fusion 360 assemblies.

