# Deja Vu - A Nightmare Comes True!! (J)

Deja Vu - A Nightmare Comes True!! (Japan).nes

- MD5: fd15b4c208dc9fa4dbea85ece75147c1
- SHA1: 5ebe0bcffd739dc47253d750ded22fda3ca9904d
- SHA256: f857746d2c855a7c0d027370871be12232bb9be3aa5e2e24dab8fde8e4f4ad58

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $EC9A, RESET $E800, IRQ $EB40.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $EB7A. Buttons in `$1C`, `$F5`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
