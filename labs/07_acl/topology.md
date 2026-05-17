# Lab 07: ACL Permit/Deny

## Objective

Verify ACL permit/deny behavior, rule priority, direction, and counters.

## Topology

```text
h1 --- s1 --- h2
```

## Rules

Example target:

- permit ICMP
- deny TCP port 80
- permit TCP port 22

