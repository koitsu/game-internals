# Jajamaru Gekimaden - Maboroshi no Kinmajou (J)

Jajamaru Gekimaden - Maboroshi no Kinmajou (Japan).nes

- MD5: 7b88c5976483d424e9acac003e946a1f
- SHA1: 909ea44da2b704e88b4058631b985897cd6ae41c
- SHA256: fd07ba29cc9da86181eb23fa3697f5a556ca97abed6f264f83178050770e4093

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 18, 8x16K PRG, 16x8K CHR. NMI $F6C0, RESET $FB71, IRQ $F6E9.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F2BC. Buttons in `$86`, `$84`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
