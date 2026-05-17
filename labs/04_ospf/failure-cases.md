# Failure Cases

## FC1: Link failure

Bring down r1-r2.

Expected:

- OSPF neighbor down
- route changes to alternate path
- bounded packet loss

## FC2: Area mismatch

Configure one side in area 0 and other side in area 1.

Expected:

- adjacency does not form

