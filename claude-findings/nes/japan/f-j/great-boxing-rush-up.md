# Great Boxing - Rush Up (J)

Great Boxing - Rush Up (Japan).nes

- MD5: c7638fbb3ec9ad6aaf8c6018ef3dfc85
- SHA1: a94f4a23dc6e336f1488120b79901fee1de05802
- SHA256: 53c59518dccaf14392490e4c534eaf5e6fe0ea3f83e6849c4b2d9e042323b00f

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C006, RESET $FFB0, IRQ $C003.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: bank 7 $D135 (controller 1) and $D223 (controller 2). Both put the held buttons in `$8E`, and $D123 and $D211 the direction in `$8D` (0 to 7, or $FF for none).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Every call of these routines was read. They want one button or one direction at a time: Start ($10) to go on, to end the demo and for the pause ($DA52), Select ($20) to change a choice, A and B for the punches ($D5B2). Controller 2 is read in some menus and for the second boxer. No list, no counter, no combination of buttons. Reset looks at no buttons.
