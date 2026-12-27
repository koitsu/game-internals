# Pro Yakyuu Satsujin Jiken! (J)

Pro Yakyuu Satsujin Jiken! (Japan).nes

- MD5: 93f3f4d7f704778af1895dc7c2d7f251
- SHA1: bb85cd8325557f2d00149bb89d9aa1e9b1fc339a
- SHA256: d941c3d4cde0c33d208a719493ed84c15dbe9f5b793de0bd8cbcb176073e5f7d

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C160, RESET $C000, IRQ $C000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C28C. Buttons in `$14`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
