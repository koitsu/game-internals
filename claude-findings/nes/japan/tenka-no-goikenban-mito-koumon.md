# Tenka no Goikenban - Mito Koumon (J)

Tenka no Goikenban - Mito Koumon (Japan).nes

- MD5: 7be4c5ae193d686448c075fe5b7c6af8
- SHA1: 1494548ea526fe07b4423f3c5952b3bb3fc6f5ae
- SHA256: 23e7a9317f3ca6ab5de26972c6d96e8c4e26539ae888320ab3368316a08d3d99

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 89, 8x16K PRG, 16x8K CHR. NMI $C1E0, RESET $C12A, IRQ $FFDF.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $D921. Buttons in `$00`, `$01`, `$3C`, `$3E`, `$02`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
