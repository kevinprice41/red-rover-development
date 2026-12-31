#!/usr/bin/env bash
# Install Red Rover Cursor skills and commands for this machine.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SKILLS_SRC="${ROOT}/.cursor/skills"
COMMANDS_SRC="${ROOT}/.cursor/commands"
SKILLS_LINK="${HOME}/.cursor/skills/red-rover"
COMMANDS_DIR="${HOME}/.cursor/commands"

CHECK_ONLY=0
if [[ "${1:-}" == "--check" ]]; then
  CHECK_ONLY=1
elif [[ "${1:-}" == "-h" || "${1:-}" == "--help" ]]; then
  cat <<'EOF'
Usage: ./scripts/setup.sh [--check]

Installs Red Rover Cursor skills by linking this repository's .cursor/skills
directory into ~/.cursor/skills/red-rover.

Installs Red Rover Cursor commands by linking each file in .cursor/commands
into ~/.cursor/commands.

  --check   Report status without changing anything
EOF
  exit 0
elif [[ $# -gt 0 ]]; then
  echo "Unknown argument: $1" >&2
  echo "Usage: ./scripts/setup.sh [--check]" >&2
  exit 1
fi

fail() {
  echo "error: $*" >&2
  exit 1
}

link_points_to() {
  local link="$1"
  local expected="$2"
  [[ -L "${link}" ]] || return 1
  local target
  target="$(readlink "${link}")"
  [[ "${target}" == "${expected}" ]]
}

install_link() {
  local link="$1"
  local expected="$2"
  local parent
  parent="$(dirname "${link}")"

  if [[ -e "${link}" || -L "${link}" ]]; then
    if link_points_to "${link}" "${expected}"; then
      echo "Already linked: ${link}"
      return 0
    fi
    fail "${link} already exists and is not this checkout. Move it aside, then re-run."
  fi

  if [[ "${CHECK_ONLY}" -eq 1 ]]; then
    echo "Missing link: ${link}"
    return 1
  fi

  mkdir -p "${parent}"
  ln -s "${expected}" "${link}"
  echo "Linked ${link} -> ${expected}"
}

echo "Red Rover development: ${ROOT}"

[[ -d "${SKILLS_SRC}" ]] || fail "missing ${SKILLS_SRC}"
[[ -d "${COMMANDS_SRC}" ]] || fail "missing ${COMMANDS_SRC}"

status=0
install_link "${SKILLS_LINK}" "${SKILLS_SRC}" || status=1

shopt -s nullglob
commands=("${COMMANDS_SRC}"/*.md)
shopt -u nullglob
[[ "${#commands[@]}" -gt 0 ]] || fail "no command files under ${COMMANDS_SRC}"

for command_src in "${commands[@]}"; do
  command_name="$(basename "${command_src}")"
  install_link "${COMMANDS_DIR}/${command_name}" "${command_src}" || status=1
done

if [[ "${CHECK_ONLY}" -eq 1 ]]; then
  if [[ "${status}" -eq 0 ]]; then
    echo "Install check passed."
    exit 0
  fi
  echo "Install check failed. Run ./scripts/setup.sh" >&2
  exit 1
fi

echo
echo "Done."
