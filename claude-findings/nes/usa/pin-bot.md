# Pin Bot (U)

Pin Bot (USA).nes

- MD5: 26ea0ff1a63a8784c8642626a56b0adb
- SHA1: 9ad07bee7b4073a4165da5559d97615e73b25faa
- SHA256: 4d471e52f0e974f331c08d305e43972e5aeadccc80946ce7b231f4a8a262e043

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 119, 8x16K PRG, 8x8K CHR. NMI $FF09, RESET $FF8C, IRQ $FF38.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F76B, bank 7 $FF21. Buttons in `$0D`, `$0C`, `$0F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
