#!/usr/bin/env bash
# Remove the local Red Rover Cursor skill and command links created by setup.sh.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SKILLS_SRC="${ROOT}/.cursor/skills"
COMMANDS_SRC="${ROOT}/.cursor/commands"
SKILLS_LINK="${HOME}/.cursor/skills/red-rover"
COMMANDS_DIR="${HOME}/.cursor/commands"

remove_link() {
  local link="$1"
  local expected="$2"

  if [[ ! -e "${link}" && ! -L "${link}" ]]; then
    echo "Not installed: ${link}"
    return 0
  fi

  if [[ -L "${link}" ]] && [[ "$(readlink "${link}")" == "${expected}" ]]; then
    rm "${link}"
    echo "Removed ${link}"
    return 0
  fi

  echo "Left in place: ${link} (not a link to this checkout)" >&2
  return 1
}

status=0
remove_link "${SKILLS_LINK}" "${SKILLS_SRC}" || status=1

shopt -s nullglob
commands=("${COMMANDS_SRC}"/*.md)
shopt -u nullglob

for command_src in "${commands[@]}"; do
  command_name="$(basename "${command_src}")"
  remove_link "${COMMANDS_DIR}/${command_name}" "${command_src}" || status=1
done

exit "${status}"
