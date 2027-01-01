# Zanac (J) (disk)

Zanac (Japan).fds

- MD5: 27c2ce4fd60739b39bb6f30c1ab558f0
- SHA1: 4409175d876a28bcb8afa857d7e97453df20a8b4
- SHA256: 585c3220e2b0b3d6bf78ae56eab8b78698a2340806f0c4b9d130d569985ddb47

## Secrets

### Continue

1. On the title hold **Select** and press **Start**. Keep both held for a moment.
2. You begin in the area where you lost the last game, up to area 10.
3. For the areas after 10, hold **Up on controller 2** as well.

At GAME OVER you can also do this at once, without the title: hold **Select** and press **Start**. This works only from area 5 on.

Confirmed: tried in the emulator.

### Extra line in the ending

1. Finish the game and wait until the names of the makers are over. It takes almost three minutes from the start of the ending. The little star then leaves its place and flies around the screen.
2. Hold **A + B on both controllers** until the star has written one more line: SEE YOU AGAIN, IN GUARDIC.

Confirmed: tried in the emulator.

## Technical details

Famicom Disk System image, 1 side. No mapper.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F5`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Continue

This section was wrong: A + B on both controllers belongs to the ending (see the next section).

### Read again: A + B on both controllers belongs to the ending

The section above is wrong. File 0 $81D1 (A + B on both) is in the routine of the ending ($80D8, called at $CF77 when bit $08 of `$10` is set). When all lines are written (`$6F` = $FE), the four buttons set `$6F` to $FD and the texts from $6100 + $D8 on are written too. The cartridge has the same thing ("SEE YOU AGAIN IN GUARDIC."). Start ends the ending.

The continue is at $7934: when a game starts (Start still held, $78C6-$78D0; if not, the demo runs), Select held keeps the area `$77`; without Select it becomes 1. Values above 10 become 10 unless Up is held on controller 2 (`$F8`). `$81` is the area you start in. At the end of an area $CF7A puts the new one into `$77`.

At GAME OVER ($80B4-$80D5) `$6282` = 0 (disk data of areas 1 to 4) goes to the title at once. Otherwise Start alone goes to the title, and Start with Select to $CE6C, a new game that takes the same way.

To test: put 5 into `$77`, title, hold Select + Start: `$81` = 5. Ending: `$6F` = $FE, then A + B on both: `$6F` = $FD.

Seen in MesenCE (26 December 2026): `$77` was set to 5 by hand on the title. Select held + Start: `$81` = 5. Start alone: `$81` = 1 and AREA 1. The way at GAME OVER was not tried.

Seen in MesenCE (26 December 2026): the ending was started by hand (JMP $80D8 written to $CE6F, then a new game) and the wait was cut short by setting `$6E` to 0. A + B on both controllers: `$6F` from $FE to $FD and the line SEE YOU AGAIN,IN GUARDIC. appeared; without the buttons it did not.

Compared with the American cartridge: the button test and the text are the same there ($E5EA, text $E749). Only the wait differs: the counter starts at $28 here ($80FA, 40 x 256 frames, about 170 seconds) and at 12 on the cartridge (about 51 seconds).

### The other secrets of the cartridge

The [American cartridge](../../usa/u-z/zanac.md) also has an area select, a sound test, another ship, hidden music and a debug mode. All uses of `$F5`, `$F7` and `$F8` on this disk were read: none of them is a test for these.
