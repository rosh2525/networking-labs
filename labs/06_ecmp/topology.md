# Lab 06: BGP ECMP

## Objective

Verify multiple equal BGP paths install and traffic survives one path failure.

## Topology

```text
        spine1
       /      \
leaf1          leaf2
       \      /
        spine2
```

## Goal

leaf1 should reach leaf2 prefixes through both spines using ECMP.

