# Failure Cases

## FC1: Active link down

Bring down one active forwarding link.

Expected:

- temporary loss
- STP reconverges
- alternate link starts forwarding

## FC2: STP disabled in loop

Only perform briefly in a controlled lab.

Expected:

- broadcast storm risk
- duplicate frames
- MAC table instability

