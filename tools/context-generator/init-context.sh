#!/usr/bin/env bash
# Usage: init-context.sh [--full] [--run "<agent command>"] [target_dir]
#
# Copies the context templates into target_dir (default: ./docs/context) and
# prints a prompt for filling them in.
#
#   --full   copy all 18 files instead of the 6 core ones
#   --run    start this command instead of printing the prompt, which is passed
#            as its last argument; the command is split on spaces
#
# Examples:
#   init-context.sh
#   init-context.sh --run "claude"
#   init-context.sh --full --run "copilot -i" ./context
set -euo pipefail

fail() { echo "init-context: $1" >&2; exit "$2"; }

usage() {
  while IFS= read -r line; do
    case "$line" in
      '#!'*) ;;
      '#'*) line="${line#\#}"; echo "${line# }" ;;
      *) break ;;
    esac
  done < "$script"
}

# Follow symlinks, so the script can be linked from a folder on PATH.
script="${BASH_SOURCE[0]}"
while [ -L "$script" ]; do
  link="$(readlink "$script")"
  case "$link" in
    /*) script="$link" ;;
    *) script="$(dirname "$script")/$link" ;;
  esac
done
here="$(cd "$(dirname "$script")" && pwd)"

run=""
full=0
target=""
while [ $# -gt 0 ]; do
  case "$1" in
    --run)
      [ -n "${2:-}" ] || fail "--run needs a command" 2
      run="$2"; shift 2 ;;
    --full) full=1; shift ;;
    -h|--help) usage; exit 0 ;;
    -*) fail "unknown option: $1" 2 ;;
    *)
      [ -z "$target" ] || fail "only one target folder is allowed" 2
      target="$1"; shift ;;
  esac
done
target="${target:-./docs/context}"

agent=()
if [ -n "$run" ]; then
  read -r -a agent <<< "$run"
  command -v "${agent[0]:-}" >/dev/null 2>&1 || fail "command not found: $run" 2
fi

# -L also catches a broken symlink.
if [ -e "$target" ] || [ -L "$target" ]; then
  fail "$target already exists; nothing was changed" 1
fi

mkdir -p "$target"
cp "$here/template/core/"* "$target/"
if [ "$full" -eq 1 ]; then
  cp "$here/template/extra/"* "$target/"
fi

prompt="$(cat "$here/prompt.txt")"
prompt="${prompt%%'{{TARGET}}'*}$target${prompt#*'{{TARGET}}'}"

echo "init-context: templates written to $target"
if [ -n "$run" ]; then
  exec "${agent[@]}" "$prompt"
fi
echo
echo "Give this prompt to your agent, in this repo:"
echo
printf '%s\n' "$prompt"
