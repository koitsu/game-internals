# Sansuu 1 Nen - Keisan Game (J)

Sansuu 1 Nen - Keisan Game (Japan).nes

- MD5: 5df859cc8c1b86d7d5868f61eefd54d0
- SHA1: 381ce9a693c946a400f9539a5a3f715d29734411
- SHA256: 64981dc51f7d52df79ce26e468ed1525ebf4ce77791dfc434604c929ad88cc6a

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 185, 2x16K PRG, 1x8K CHR. NMI $AC45, RESET $8000, IRQ $805E.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $AEFE. Buttons in `$64`, `$06`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
