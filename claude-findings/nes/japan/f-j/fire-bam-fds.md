# Fire Bam (J) (disk)

Fire Bam (Japan).fds

- MD5: 13c91da0b736c81c8efcf0285bf94027
- SHA1: 7d240555d8cd9eccc51f2fcafd0193cee7475cc2
- SHA256: b4960575d7a6d65b8e874d91004f9f79f337538c33b78c9943b4d8e105fca0cf

## Secrets

None that a normal controller can do.

### Leftover: test codes of the makers

Two combinations are still checked, one for a test mode whose effect was not worked out, and one that by the code gives all items. A normal controller cannot do this, because it needs opposite directions pressed together.

Not tried yet: this comes from reading the game's code.

## Technical details

Status: **read in the code.** Nothing was run.

`$1C` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code (file 2)

- $83A1: `$1C` = $FC (A + B + Select + Start + Up + Down) sets `$DF94` = 1. It is looked at in files 2, 12 and 13, for example at file 13 $8666, where a table is then not used.
- $906A: `$1C` = $F3 (A + B + Select + Start + Left + Right) goes to $91E1: `$DFD1` = 0, `$DFCA` to `$DFCD` = $FF, `$DFAC` = 4.
