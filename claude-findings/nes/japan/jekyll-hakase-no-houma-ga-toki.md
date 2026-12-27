# Jekyll Hakase no Houma ga Toki (J)

Jekyll Hakase no Houma ga Toki (Japan).nes

- MD5: dea3209b1fd62a5f2bca4efd36ccbdc5
- SHA1: eb2ebe8fd39a284d02d90e040a2f3d365d97ed53
- SHA256: 8c16ae84187aa35587f875023815f166864bbf91e92faff8a7a2c28a63a51122

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $D12A, RESET $D094, IRQ $D283.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $DF52. Buttons in `$20`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
