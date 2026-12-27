# Kawa no Nushi Tsuri (J)

Kawa no Nushi Tsuri (Japan).nes

- MD5: 847288f5376ff7fcccffb0826a18f070
- SHA1: 8ad15b4d26610d164f19754e15f9afb8c1804796
- SHA256: b4c33fa5e2d7d55f6a8835abf7c61ea90675bce193c812556ae9b1439077648a

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C010, RESET $FFD0, IRQ $C000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E641. Buttons in `$07C0`, `$71`, `$72`, `$0734`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
