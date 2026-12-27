# Puzznic (J)

Puzznic (Japan).nes

- MD5: 29caed4dd60437bc291127b533d74a70
- SHA1: c8233aa3fc687230bff9ebdf1d116a7f3564da9a
- SHA256: 30fa4a6bbe563ffc5cf66e0ee36f6e9dee02df8b1de4d38a721bbf6c344fe238

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $85D6, RESET $8000, IRQ $8621.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8E80. Buttons in `$F5`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
