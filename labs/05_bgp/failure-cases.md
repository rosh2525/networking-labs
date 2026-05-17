# Failure Cases

## FC1: Wrong remote ASN

Configure incorrect `remote-as`.

Expected:

- BGP session does not establish.
- Neighbor may stay Active/OpenSent or reset.

## FC2: Missing network statement

Do not advertise loopback.

Expected:

- session Established but route missing.

