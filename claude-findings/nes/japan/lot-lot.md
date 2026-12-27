# Lot Lot (J)

Lot Lot (Japan).nes

- MD5: ca1c52e289bdbcc96732041600a62299
- SHA1: 11e99121a9b88e861759318a3fcc46443d819bc2
- SHA256: d65e250307dd142f468deb958e383a86f049ed059a8d35237a2eb98fed43c043

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $802B, RESET $8000, IRQ $8070.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $851D. Buttons in `$16`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
