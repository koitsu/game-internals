# Videomation (U)

Videomation (USA).nes

- MD5: 215ec3203a07e2fd3730b8ac186084ff
- SHA1: d076dc6b63c856217a447e5251b5a250927b9bb8
- SHA256: 3b33fe1b73d99b1231b1b384ded66504905e3169876648e06bf557edf3ebe7bd

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 13, 2x16K PRG, no CHR ROM. NMI $C018, RESET $FF90, IRQ $C19B.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8113, bank 1 $D611. Buttons in `$14`, `$15`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
