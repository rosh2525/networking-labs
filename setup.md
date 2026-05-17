# Setup

These labs assume an Ubuntu Linux environment with sudo access. The recommended local setup is OrbStack with the `arista-lab` Ubuntu machine.

## Install packages

```bash
sudo apt update
sudo apt install -y openvswitch-switch mininet tcpdump iproute2 lldpd iperf3 frr frr-pythontools tree git
sudo systemctl enable --now openvswitch-switch
sudo systemctl enable --now lldpd
```

## Verify tools

```bash
ovs-vsctl --version
mn --version
tcpdump --version
iperf3 --version
vtysh --version || true
```

## Smoke test

```bash
sudo scripts/smoke_mininet_ovs.sh
```

Expected result:

```text
*** Results: 0% dropped
```

Mininet may show:

```text
Error setting resource limits. Mininet's performance may be affected.
```

That warning is acceptable for these learning labs.

