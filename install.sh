#!/usr/bin/env bash
# One-line installer for the meta-title-description-sop agent skill (Mac and Linux).
#
# Run it in Terminal:
#   curl -fsSL https://raw.githubusercontent.com/albertalbs/meta-title-description-lengths-for-seo-ai-search/main/install.sh | bash
#
# Or download it first, read it, then run:  bash install.sh
#
# What it does
#   1. Gets the skill folder: from this repository if you run the script inside a clone,
#      otherwise from the GitHub archive (main branch, or a release tag with --ref).
#   2. Copies it into the global skills folder of every AI tool it finds on this computer:
#        Claude Code        ~/.claude/skills          (Cursor and OpenCode read it too)
#        Codex, Gemini CLI  ~/.agents/skills          (Cursor and OpenCode read it too)
#        Antigravity        ~/.gemini/config/skills
#        GitHub Copilot     ~/.copilot/skills
#        Cursor             ~/.cursor/skills           (only if neither shared folder was used)
#        OpenCode           ~/.config/opencode/skills  (only if neither shared folder was used)
#      If it finds none of these tools, it installs to ~/.claude/skills and ~/.agents/skills.
#   3. Replaces only an older copy of this one skill folder. Nothing else is touched.
#
# Options (when you run the file, or after "bash -s --" in the one-liner)
#   --tools claude,agents,antigravity,copilot,cursor,opencode   install to these only
#   --ref v1.0.0                                                install a release tag instead of main
#   --source <folder>                                           install from a local skill folder
#
# Claude.ai and ChatGPT cannot be scripted: upload the release ZIP in their settings (see INSTALL.md).
#
# Author: bestseo-tips (Albert Adaikkalam, https://bestseo.tips). License: Apache 2.0.
set -euo pipefail

SKILL="meta-title-description-sop"
REPO="albertalbs/meta-title-description-lengths-for-seo-ai-search"
TOOLS=""
REF="main"
SOURCE=""
ARCHIVE_URL=""
HOME_DIR="${HOME}"

while [ $# -gt 0 ]; do
  case "$1" in
    --tools) TOOLS="$2"; shift 2 ;;
    --ref) REF="$2"; shift 2 ;;
    --source) SOURCE="$2"; shift 2 ;;
    --archive-url) ARCHIVE_URL="$2"; shift 2 ;;
    --home) HOME_DIR="$2"; shift 2 ;;
    *) echo "Unknown option: $1" >&2; exit 1 ;;
  esac
done

TMP=""
cleanup() { if [ -n "$TMP" ]; then rm -rf "$TMP"; fi; }
trap cleanup EXIT

# ---- 1. find the skill folder
if [ -z "$SOURCE" ]; then
  HERE=""
  if [ -n "${BASH_SOURCE[0]:-}" ] && [ -f "${BASH_SOURCE[0]}" ]; then
    HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
  fi
  if [ -n "$HERE" ] && [ -f "$HERE/skill/$SKILL/SKILL.md" ]; then
    SOURCE="$HERE/skill/$SKILL"
  else
    if [ -z "$ARCHIVE_URL" ]; then
      KIND="heads"; [ "$REF" != "main" ] && KIND="tags"
      ARCHIVE_URL="https://github.com/$REPO/archive/refs/$KIND/$REF.tar.gz"
    fi
    TMP="$(mktemp -d)"
    echo "Downloading $ARCHIVE_URL"
    if command -v curl >/dev/null 2>&1; then
      curl -fsSL "$ARCHIVE_URL" -o "$TMP/repo.tar.gz"
    elif command -v wget >/dev/null 2>&1; then
      wget -q "$ARCHIVE_URL" -O "$TMP/repo.tar.gz"
    else
      echo "Please install curl or wget first." >&2; exit 1
    fi
    tar -xzf "$TMP/repo.tar.gz" -C "$TMP"
    FOUND="$(find "$TMP" -type f -path "*/$SKILL/SKILL.md" | head -n 1)"
    if [ -z "$FOUND" ]; then echo "Could not find $SKILL/SKILL.md in the download." >&2; exit 1; fi
    SOURCE="$(dirname "$FOUND")"
  fi
fi
[ -f "$SOURCE/SKILL.md" ] || { echo "No SKILL.md in $SOURCE" >&2; exit 1; }

# ---- 2. pick the target folders
dir_for() {
  case "$1" in
    claude) echo "$HOME_DIR/.claude/skills" ;;
    agents) echo "$HOME_DIR/.agents/skills" ;;
    antigravity) echo "$HOME_DIR/.gemini/config/skills" ;;
    copilot) echo "$HOME_DIR/.copilot/skills" ;;
    cursor) echo "$HOME_DIR/.cursor/skills" ;;
    opencode) echo "$HOME_DIR/.config/opencode/skills" ;;
    *) echo "" ;;
  esac
}
has() { [ -e "$HOME_DIR/$1" ]; }

PICK=""
if [ -n "$TOOLS" ]; then
  for t in $(echo "$TOOLS" | tr ',' ' '); do
    t="$(echo "$t" | tr '[:upper:]' '[:lower:]')"
    if [ -z "$(dir_for "$t")" ]; then echo "Unknown tool '$t'. Use: claude, agents, antigravity, copilot, cursor, opencode" >&2; exit 1; fi
    PICK="$PICK $t"
  done
else
  has .claude && PICK="$PICK claude"
  if has .codex || has .agents || has .gemini/settings.json || has .gemini/skills; then PICK="$PICK agents"; fi
  if has .gemini/antigravity || has .gemini/config; then PICK="$PICK antigravity"; fi
  has .copilot && PICK="$PICK copilot"
  SHARED=0
  case " $PICK " in *" claude "*|*" agents "*) SHARED=1 ;; esac
  if has .cursor && [ "$SHARED" = 0 ]; then PICK="$PICK cursor"; fi
  if has .config/opencode && [ "$SHARED" = 0 ]; then PICK="$PICK opencode"; fi
  [ -z "$PICK" ] && PICK="claude agents"
fi

# ---- 3. copy
echo "Installing the $SKILL skill"
DONE=" "
for k in $PICK; do
  case "$DONE" in *" $k "*) continue ;; esac
  DONE="$DONE$k "
  DIR="$(dir_for "$k")"
  DEST="$DIR/$SKILL"
  mkdir -p "$DIR"
  if [ "$(basename "$DEST")" = "$SKILL" ] && [ -d "$DEST" ]; then rm -rf "$DEST"; fi
  cp -R "$SOURCE" "$DEST"
  printf '  %-12s %s\n' "$k" "$DEST"
done

if ! command -v python3 >/dev/null 2>&1; then
  echo "Note: Python 3 was not found. The writing rules work without it; the check and audit scripts need it (python.org)."
fi

echo "Done. Restart your AI tools, then ask: Write a meta title and meta description for <your URL>, then check them."
echo "Claude.ai and ChatGPT: upload the release ZIP in their settings (INSTALL.md has the steps)."
