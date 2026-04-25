#!/usr/bin/env bash
set -euo pipefail

FUSION_DIR="$HOME/Library/Application Support/Autodesk/Autodesk Fusion 360/API/Scripts/MasterBOM_HTML"
BACKUP_DIR="${FUSION_DIR}.bak"

if [ ! -d "$BACKUP_DIR" ]; then
  printf 'Backup not found: %s\n' "$BACKUP_DIR"
  exit 1
fi

if [ -d "$FUSION_DIR" ]; then
  printf 'Removing deployed Fusion add-in folder: %s\n' "$FUSION_DIR"
  rm -rf "$FUSION_DIR"
fi

printf 'Restoring backup from %s to %s\n' "$BACKUP_DIR" "$FUSION_DIR"
mv "$BACKUP_DIR" "$FUSION_DIR"
printf 'Restore complete.\n'
