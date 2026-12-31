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

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $D2C4, RESET $FFF3, IRQ $CD73.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 15 $D127. Buttons in `$28`, `$35`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen. 15:$D1B8 turns every press into a letter (ABSXUDLR for one controller, small letters for the other) and puts it into a queue at `$0400`. The menus take the letters out one at a time ($D18D); no list of letters is compared.
