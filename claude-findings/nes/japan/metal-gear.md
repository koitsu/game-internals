# Metal Gear (J)

Metal Gear (Japan).nes

- MD5: c8b808643a90aeb805556ddae8dc6108
- SHA1: 5fbff72f40a9c04240f71ae04188da78efdc1111
- SHA256: da3ce676296d1b01ee4415dc926cf74abde2267d51202e309b9eb006868a7088

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C059, RESET $C001, IRQ $C0A4.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $FF43. Buttons in `$84`, `$85`, `$87`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
