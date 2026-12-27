# Days of Thunder (U)

Days of Thunder (USA).nes

- MD5: 0c16219329fbe5f423ed76b570d99f45
- SHA1: c731c934c2e7511653c7db96f937370665d069e6
- SHA256: 206e1781c684dc46c3f0561a7ac2c40992560d600c36662497b262148ec509d5

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $8059, RESET $FDF5, IRQ $805C.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C0EF. Buttons in `$0210`, `$12`, `$13`, `$020E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
