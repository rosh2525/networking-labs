#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 1 ]]; then
  echo "usage: $0 <lab-dir>" >&2
  exit 1
fi

lab_dir="$1"
artifact_dir="$lab_dir/artifacts"
mkdir -p "$artifact_dir"

{
  echo "=== date ==="
  date
  echo
  echo "=== uname ==="
  uname -a
  echo
  echo "=== ip -br link ==="
  ip -br link || true
  echo
  echo "=== ip route ==="
  ip route || true
  echo
  echo "=== ovs-vsctl show ==="
  ovs-vsctl show || true
  echo
  echo "=== ovs bridges ==="
  ovs-vsctl list-br || true
} > "$artifact_dir/system_snapshot.txt"

echo "wrote $artifact_dir/system_snapshot.txt"

