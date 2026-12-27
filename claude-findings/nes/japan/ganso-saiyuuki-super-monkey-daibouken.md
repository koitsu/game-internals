# Ganso Saiyuuki - Super Monkey Daibouken (J)

Ganso Saiyuuki - Super Monkey Daibouken (Japan).nes

- MD5: d202b6670e42c9b4eefaa0c57156d910
- SHA1: 67302578000fb0406e317576c3544496c47ab3e3
- SHA256: 189606e3e73a1f13a564cc82374e4311124bd130b3c9cdcac008254643d06014

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $ADF9, RESET $F049, IRQ $FFF0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $AEC5. Buttons in `$0320`, `$0321`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
