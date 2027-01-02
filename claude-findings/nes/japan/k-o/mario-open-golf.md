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

### Change the wind with controller 2

It works only in **TRAINING**.

1. In the CLUB HOUSE choose **TRAINING** (the fourth line), then a course and a hole.
2. On the view from above, go to the box with the swings (**SLOW, NORMAL, FAST**). If the box with the clubs is open, press B on controller 1 first.
3. Press **A on controller 2** to turn the wind a little. 16 presses are a full turn.
4. Press **B on controller 2** to make the wind stronger by 1. After 9 comes 0.

The arrow and the number for the wind change at once.

Confirmed: tried in the emulator. For a normal round it is from the code only that it does nothing.

The American version, [NES Open Tournament Golf](../../usa/k-o/nes-open-tournament-golf.md), has the same secret.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $D2C4, RESET $FFF3, IRQ $CD73.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. The names and passwords, if the game has any, were not read for special words.

Pad routine: bank 15 $D11B. `$14` held, `$16` repeated, `$18` new; controller 2 in `$15`, `$17`, `$19`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The other uses of the buttons are ordinary: menus, movement, pause or leaving a screen. Bank 15 $D1B8 turns every press into a letter (ABSXUDLR for one controller, small letters for the other) and puts it into a queue at `$0400`. The menus take the letters out one at a time ($D18D); no list of letters is compared.

### The wind

The letter a goes to bank 13 $8996 (direction `$95` + $10) and b to $89A3 (strength `$96` + 1, 0 after 9). Both want bit 7 of `$04F6`, which only the training sets (bank 15 $D991, called from bank 4 $BAF6).

Seen in MesenCE (1 January 2027), TRAINING, `$95`/`$96`: 00/00, after A 10/00, after B 10/01, after more presses 30/03; `$04F6` = $80. In stroke play `$04F6` was 0; the presses were not tried there.
