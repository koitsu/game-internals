# Terra Cresta (U)

Terra Cresta (USA).nes

- MD5: 55a9ae3277b79c74e159cac40593388d
- SHA1: 7815aa594bcf3300c5c142847433cc895464b176
- SHA256: 69b5c084bd304f6419056545fc1486678317918e4ab8ed1e3257455728d21b9d

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C709, RESET $C494, IRQ $C494.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $D748. Buttons in `$1C`, `$18`, `$1E`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
