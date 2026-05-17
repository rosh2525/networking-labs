# networking-labs

Hands-on L2/L3 network validation lab book for network test engineering interviews and portfolio work.

This repo is designed to prove more than "I know commands." Each lab contains a topology, configuration, expected behavior, packet captures, failure cases, debug notes, and artifacts.

## Labs

| Lab | Feature | Main tools | Required failure case |
| --- | --- | --- | --- |
| 01 | VLAN | Open vSwitch, Mininet, tcpdump | VLAN missing on trunk |
| 02 | STP | Open vSwitch, Mininet, tcpdump | Loop or active link failure |
| 03 | LAG | Open vSwitch bond, iperf3, counters | Member link down |
| 04 | OSPF | FRR, tcpdump | Link down or area mismatch |
| 05 | BGP | FRR, tcpdump | Wrong remote ASN |
| 06 | ECMP | FRR, iperf3, counters | Spine/uplink failure |
| 07 | ACL | OVS/OpenFlow or Linux firewall, tcpdump | Wrong rule direction or priority |
| 08 | QoS intro | Linux tc, iperf3, tcpdump | Wrong marking or policy not applied |

## Lab Contract

Every lab must include:

- `topology.md`: diagram, addressing, VLANs, ASNs, ports.
- `commands.sh`: reproducible build/config/verification commands.
- `expected.md`: expected reachability, control-plane state, counters, and packet behavior.
- `failure-cases.md`: deliberate breakage and expected symptoms.
- `debug-notes.md`: root-cause notes and debugging evidence.
- `captures/`: packet captures such as `.pcap` files.
- `artifacts/`: command outputs, counters, logs, screenshots, reports.

## Running

Start inside the Ubuntu/OrbStack lab machine:

```bash
cd ~/networking-labs
sudo scripts/smoke_mininet_ovs.sh
```

Then run individual lab scripts:

```bash
sudo labs/01_vlan/commands.sh
```

## Evidence Standard

A lab is complete only when it has:

1. Working positive case.
2. Failing negative case.
3. Packet capture or protocol/counter proof.
4. Debug note explaining the root cause.
5. Clean cleanup instructions.

