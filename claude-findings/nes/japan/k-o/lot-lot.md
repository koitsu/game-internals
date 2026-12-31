# Lot Lot (J)

Lot Lot (Japan).nes

- MD5: ca1c52e289bdbcc96732041600a62299
- SHA1: 11e99121a9b88e861759318a3fcc46443d819bc2
- SHA256: d65e250307dd142f468deb958e383a86f049ed059a8d35237a2eb98fed43c043

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $802B, RESET $8000, IRQ $8070.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $851D. Buttons in `$16`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
