# Changelog

All notable changes to the MasterBOM_HTML tool will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Initial project structure with README.md and MasterBOM_Summary.md

### Changed
- 

### Fixed
- 

---

## [1.0.0] - 2026-04-11

### Added
- Full aggregated adjacency list hierarchy (no duplicate sub-trees for identical sibling components)
- Part Number support (pulls from `comp.partNumber`, falls back to component name)
- Nesting Level column in flat part list
- Leaf node detection and visual highlighting (blue in table)
- Filterable flat part list:
  - Search by Part Number or Part Name
  - Level checkboxes (0, 1, 2, ...)
  - "Leaf Nodes Only" checkbox
- Performance improvements with caching for physical properties and part numbers
- LowCalculationAccuracy mode for faster execution
- Automatic creation of output folder: `~/Documents/MasterBOM_Output/`
- Both HTML (interactive tree + table) and CSV (spreadsheet-ready) output
- Clean leaf node styling attempt (blue dot)

### Changed
- Switched from per-occurrence to aggregated hierarchy model
- Improved mass calculation with fallback logic
- Moved filters to only affect the flat part list (tree remains fully interactive)

### Fixed
- Corrected occurrence quantity handling (each occurrence now contributes qty = 1)
- Fixed hierarchy key usage to prevent sibling/cousin expansion bugs
- Resolved JavaScript template literal errors in HTML generation

### Known Issues (Parked)
- Leaf nodes in the hierarchy tree still show a small disclosure arrow in some browsers (cosmetic only — functionality is correct)

---

## [0.1.0] - Early Development (April 2026)

### Added
- Basic traversal of component browser
- Material and mass extraction
- Initial HTML tree + flat table output
- CSV export

---

## How to Update This File

When making changes:
1. Add a new section at the top under `[Unreleased]`
2. Move completed changes to a new version section when releasing
3. Use `Added`, `Changed`, `Fixed`, `Removed` categories

