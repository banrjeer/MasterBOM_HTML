# MasterBOM_HTML - Project Summary

**Last Updated**: April 11, 2026

## Project Goal

Create a reliable, custom **Master BOM** tool for Fusion 360 that:
- Reads the live component browser / assembly tree on demand
- Builds a clean **aggregated adjacency list** (no duplicate sub-trees for identical sibling components)
- Pulls Material, Mass, Level, Is Leaf, and Part Number information
- Generates both an **interactive HTML** file and a **clean CSV** export
- Stays perfectly synced with design changes

## Current Capabilities

### Core Features
- Aggregated hierarchy tree (same-name siblings are combined with correct total quantity)
- Full nesting level tracking (Level 0 = root, higher = deeper)
- Automatic leaf node detection
- Part Number support (`comp.partNumber` with fallback to component name)
- Material and Mass extraction (with caching for performance)
- Leaf nodes highlighted in blue in both tree and table
- Filterable flat part list (search + level checkboxes + "Leaf Nodes Only")

### Output
- **HTML**: Interactive collapsible tree + filtered table (best for browsing)
- **CSV**: Clean spreadsheet version with all columns (best for Excel/Google Sheets)
- Both files saved to: `~/Documents/MasterBOM_Output/`

### Performance
- Uses caching for physical properties and part numbers
- Runs in LowCalculationAccuracy mode for speed
- Significantly improved from initial versions (still benefits from manually calculating Physical Properties first)

## File Structure (Recommended)

