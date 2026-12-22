#!/usr/bin/env bash
# Backup script pattern.
#
# DISCLAIMER: Provided as-is, with no warranty. You are responsible for
# your own setup. Back up and test restores first. No liability for
# damage, data loss, or downtime; no support is guaranteed. See NOTICE
# and LICENSE. Questions: code@stormrig.net (reviewed as time allows).
set -euo pipefail

CONFIG_FILE="${1:-./backup.env}"
if [[ ! -f "$CONFIG_FILE" ]]; then
  echo "Config not found: $CONFIG_FILE" >&2
  echo "Copy backup.env.example to backup.env and edit it first." >&2
  exit 2
fi
# shellcheck disable=SC1090
source "$CONFIG_FILE"

: "${BACKUP_NAME:?Set BACKUP_NAME in backup.env}"
: "${SOURCE_DIR:?Set SOURCE_DIR in backup.env}"
: "${DEST_DIR:?Set DEST_DIR in backup.env}"
KEEP="${KEEP:-7}"

if [[ "$SOURCE_DIR" == /path/to/* || "$DEST_DIR" == /path/to/* ]]; then
  echo "Replace the /path/to placeholders in backup.env first." >&2
  exit 2
fi
if [[ ! -d "$SOURCE_DIR" ]]; then
  echo "Source directory does not exist: $SOURCE_DIR" >&2
  exit 2
fi
if ! [[ "$KEEP" =~ ^[0-9]+$ ]] || [[ "$KEEP" -lt 1 ]]; then
  echo "KEEP must be a positive whole number." >&2
  exit 2
fi

mkdir -p "$DEST_DIR"
stamp="$(date +%Y%m%d-%H%M%S)"
archive="$DEST_DIR/${BACKUP_NAME}-${stamp}.tar.gz"

tar -czf "$archive" -C "$(dirname "$SOURCE_DIR")" "$(basename "$SOURCE_DIR")"
sha256sum "$archive" > "$archive.sha256"

# Retention: keep the newest $KEEP archives for this backup name.
mapfile -t old_archives < <(
  find "$DEST_DIR" -maxdepth 1 -type f -name "${BACKUP_NAME}-*.tar.gz"     -printf '%T@ %p\n' | sort -nr | tail -n "+$((KEEP + 1))" | cut -d' ' -f2-
)
for old in "${old_archives[@]}"; do
  rm -f -- "$old" "$old.sha256"
done

echo "Created $archive"
echo "Checksum $archive.sha256"
