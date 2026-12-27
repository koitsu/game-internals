# The Triathron (J)

Triathron, The (Japan).nes

- MD5: 7f68fc451727a6c1f410b4c1d592d46b
- SHA1: a5c590aa484beffa56606d394be6f86dc5327c3e
- SHA256: bbef1fb97a02992957d053d23a7ddb467ef248a233ab9338ebe2ce7353f9fcf1

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $CD8A, RESET $C000, IRQ $C000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $D1E7. Buttons in `$F5`, `$00`, `$01`, `$02`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
