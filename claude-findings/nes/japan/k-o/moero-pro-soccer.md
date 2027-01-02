# Moero!! Pro Soccer (J)

Moero!! Pro Soccer (Japan).nes

- MD5: dc8160f3c20a79d86ca5932f249aec75
- SHA1: 22b8851a54a245ce5615de91eda0eab4eb5bcb8b
- SHA256: b5391f654dc46e1182c41c14941f7271b3643e7e9f5fbaf9b451079aed760353

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 92, 16x16K PRG, 16x8K CHR. NMI $07FD, RESET $8001, IRQ $FFF9.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: bank 0 $840C. The tests use `$53`, `$54`, `$5E` and `$5F`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The uses are ordinary: Start or A in the menus, Select, the D-pad, the page with 16 letters or numbers (bank 10 $87B5), and A or Start to go back to the title (bank 10 $92BA).
