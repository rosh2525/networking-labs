#!/usr/bin/env bash
set -euo pipefail

lab_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
repo_root="$(cd "$lab_dir/../.." && pwd)"

echo "[01_vlan] cleaning old Mininet/OVS state"
sudo "$repo_root/scripts/cleanup.sh" >/dev/null 2>&1 || true

echo "[01_vlan] running VLAN isolation and trunking lab"
sudo python3 "$lab_dir/topo.py"

if [[ -n "${SUDO_USER:-}" ]]; then
  sudo chown -R "$SUDO_USER":"$SUDO_USER" "$lab_dir/artifacts" "$lab_dir/captures" || true
fi

echo "[01_vlan] done"
echo "[01_vlan] artifacts:"
find "$lab_dir/artifacts" "$lab_dir/captures" -maxdepth 1 -type f -print | sort
