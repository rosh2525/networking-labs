# Failure Cases

## FC1: Member down

Disable one LAG member.

Expected:

- traffic continues on remaining member
- counters show traffic only on active member

## FC2: LAG mismatch

Misconfigure one side of the LAG.

Expected:

- LAG does not form cleanly or traffic blackholes

