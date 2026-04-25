#!/usr/bin/env bash
set -euo pipefail

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
FUSION_DIR="$HOME/Library/Application Support/Autodesk/Autodesk Fusion 360/API/Scripts/MasterBOM_HTML"
BACKUP_DIR="${FUSION_DIR}.bak"

printf 'Deploying MasterBOM_HTML to Fusion 360 scripts...\n'

if [ -d "$FUSION_DIR" ]; then
  if [ -d "$BACKUP_DIR" ]; then
    printf 'Removing existing backup: %s\n' "$BACKUP_DIR"
    rm -rf "$BACKUP_DIR"
  fi
  printf 'Backing up current Fusion add-in folder to: %s\n' "$BACKUP_DIR"
  cp -a "$FUSION_DIR" "$BACKUP_DIR"
fi

mkdir -p "$FUSION_DIR"
printf 'Deploying only the Python add-in file to Fusion: %s\n' "$FUSION_DIR"
cp -f "$PROJECT_DIR/MasterBOM_HTML.py" "$FUSION_DIR/"

printf 'Deployment complete.\n'
printf 'To restore the previous version, run: ./restore.sh\n'
