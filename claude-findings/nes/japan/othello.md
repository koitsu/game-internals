# Othello (J)

Othello (Japan).nes

- MD5: 1f47e4b13c8a8b4c0b0a7065dcacf44d
- SHA1: 2717989f03dce50e318e740e58eef88dc5743c07
- SHA256: 0ab269862e2063651a7b39460cea06bc21453418b92b157fd31c900105b2e625

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 185, 2x16K PRG, 1x8K CHR. NMI $D23D, RESET $8000, IRQ $805E.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $D4FF. Buttons in `$06`, `$07`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
