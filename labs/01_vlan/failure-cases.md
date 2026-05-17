# Failure Cases

## FC1: VLAN missing on trunk

Remove VLAN 10 from one trunk.

Expected symptom:

- h1 cannot reach h3.
- h2 can still reach h4 if VLAN 20 remains allowed.

Debug evidence:

- `ovs-vsctl show`
- trunk allowed VLAN list
- failed h1-to-h3 ping
- packet capture showing ARP request not reaching remote VLAN 10 host

## FC2: Wrong access VLAN

Put h3 access port in VLAN 20 instead of VLAN 10.

Expected symptom:

- h1 cannot reach h3.
- h3 may see VLAN 20 traffic depending on addressing/config.

