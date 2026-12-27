# Uncharted Waters (U)

Uncharted Waters (USA).nes

- MD5: fbc0b8844db48ab0fbf7825524f775ef
- SHA1: 1e455c5bdce08b971e911f2211744b9e434ba94d
- SHA256: 8534d65168c926deb601f12df524b686c77efb63b9c9ab01485ed1db91894a6f

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

The game's text contains the words SECRET. They may belong to an ordinary menu; no button code that leads to them was found.

## Technical details

Mapper 5, 32x16K PRG, 16x8K CHR. NMI $F64C, RESET $F500, IRQ $FF3E.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 31 $FA06. Buttons in `$9C`, `$9D`, `$9E`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SECRET. They can be part of an ordinary menu; no button code that leads to them was found.
