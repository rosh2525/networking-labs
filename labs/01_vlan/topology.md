# Lab 01: VLAN Isolation and Trunking

## Objective

Verify VLAN isolation and trunk forwarding between two switches.

## Topology

```text
h1 VLAN10 --- s1 === trunk VLAN10,20 === s2 --- h3 VLAN10
h2 VLAN20 --- s1 === trunk VLAN10,20 === s2 --- h4 VLAN20
```

## Addressing

| Host | VLAN | IP |
| --- | --- | --- |
| h1 | 10 | 10.0.10.1/24 |
| h3 | 10 | 10.0.10.2/24 |
| h2 | 20 | 10.0.20.1/24 |
| h4 | 20 | 10.0.20.2/24 |

## Capture Plan

Capture ARP on h1 and h2-facing ports. VLAN 10 ARP should not appear in VLAN 20.

