# Pennant League!! - Home Run Nighter (J)

Pennant League!! - Home Run Nighter (Japan).nes

- MD5: 6d825f6c8f3a59c1228ae9b9cdba4893
- SHA1: 30b02626f7432213b828ab245d7b0335d7b5baf5
- SHA256: aec816a1d69f9c2de7f029d2c7a008bce1d0f349ed3e1a2ceca0651f1c26318d

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C05D, RESET $FFD0, IRQ $C0AE.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $D4CF. Buttons in `$C7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 7 $D764: "HOMERUN NIGH"
