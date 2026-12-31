# Mother (J)

Mother (Japan).nes

- MD5: bf1e0bc9c390fdbb2b3ca22d784db7d2
- SHA1: abd9710251cc5c99152f87b0b4078a3a40fe2950
- SHA256: ac14a63c080d810adcc1f43c102fcab8740425bd7404050216790aedc396ee2b

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $F892, RESET $FF40, IRQ $FE7B.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 15 $FEC3. Buttons in `$C0`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
