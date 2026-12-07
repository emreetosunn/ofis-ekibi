#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
if [[ "$(uname -s)" != Darwin ]]; then echo "Bu paket macOS içindir." >&2; exit 1; fi
export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"
for node_bin in /opt/homebrew/opt/node@22/bin /usr/local/opt/node@22/bin; do
  if [[ -x "$node_bin/node" ]]; then export PATH="$node_bin:$PATH"; break; fi
done
packages=()
command -v git >/dev/null && git --version >/dev/null 2>&1 || packages+=(git)
command -v node >/dev/null && command -v npm >/dev/null && command -v npx >/dev/null && node -e 'const [major,minor,patch]=process.versions.node.split(".").map(Number); const minimum={22:[23,4],24:[22,1],26:[12,1]}[major]; process.exit(minimum && (minor>minimum[0] || minor===minimum[0] && patch>=minimum[1]) ? 0 : 1)' || packages+=(node@22)
command -v ffmpeg >/dev/null && command -v ffprobe >/dev/null && ffmpeg -version | awk 'NR==1 && $3+0 >= 7 {good=1} END {exit !good}' || packages+=(ffmpeg)
command -v python3.11 >/dev/null || packages+=(python@3.11)
if (( ${#packages[@]} )); then
  if ! command -v brew >/dev/null; then
    printf '%s\n' "Eksik sistem araçları için Homebrew kuruluyor. macOS bu adımda parola veya geliştirici araçları isteyebilir."
    tmp="$(mktemp -d)"
    trap 'rm -f "$tmp/brew-install.sh"; rmdir "$tmp" 2>/dev/null || true' EXIT
    curl -fsSL --retry 3 https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh -o "$tmp/brew-install.sh"
    /bin/bash "$tmp/brew-install.sh"
  fi
  brew install "${packages[@]}"
  for pkg in "${packages[@]}"; do export PATH="$(brew --prefix "$pkg")/bin:$PATH"; done
fi
python3.11 scripts/kur.py "$@"
