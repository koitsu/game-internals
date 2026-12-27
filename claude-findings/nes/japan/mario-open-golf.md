# Mario Open Golf (J)

Mario Open Golf (Japan) (Rev 1).nes

- MD5: b83af3771f5ea0e184fff657b8382098
- SHA1: 30d5bde79923c4772fcb55c9c92592ab4ef6c49e
- SHA256: d0f9422024851881ce812c3f0d7366f33b11c1e8706d3eb3fb60fac79e6e1ef1

Mario Open Golf (Japan).nes

- MD5: 6f460f2bd150e9312a16ef3bc44c86e6
- SHA1: 5464fcad88c4734567ab76d44beae903d932d236
- SHA256: e061826f5855192e23a72ff80346d9ac88bef48f3a95623594ad18e39048b5bb

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $D2C4, RESET $FFF3, IRQ $CD73.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $D127. Buttons in `$28`, `$35`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Mapper 1, 16x16K PRG, no CHR ROM. NMI $D2C4, RESET $FFF3, IRQ $CD73.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Mario Open Golf (Japan) (Rev 1).nes`.
