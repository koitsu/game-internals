# Nightshade (U)

Nightshade (USA).nes

- MD5: 130a0a6159f3061a8f4533e062b97f57
- SHA1: 8cb19862d22fad9b77d1e8bbea4596ea8992e0b1
- SHA256: 0edb417e302236b92171bde4d38bbc90e923d334e387f392d11c6820abc22920

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

The game's text contains the words SECRET. They may belong to an ordinary menu; no button code that leads to them was found.

## Technical details

Mapper 4, 16x16K PRG, 32x8K CHR. NMI $E446, RESET $E471, IRQ $E443.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C36D, bank 15 $E7D5. Buttons in `$00`, `$6A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SECRET. They can be part of an ordinary menu; no button code that leads to them was found.
