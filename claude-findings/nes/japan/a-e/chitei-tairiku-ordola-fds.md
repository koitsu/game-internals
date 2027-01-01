# Chitei Tairiku Ordola (J) (disk)

Chitei Tairiku Ordola (Japan).fds

- MD5: c8af523ac2668791658300b270126f77
- SHA1: b0215f6ece2ece69c56cb149ee3946bc4d30d96b
- SHA256: b0c5dce4fef89a619b2b207da4cbbff201d896575d250f015bc25b8824113959

## Secrets

### Nothing can hit you

1. During the game press **Start** for the pause.
2. Hold **A + B + Select** on controller 1.
3. With these three held, press **Start** to end the pause. From now on enemies and shots do not kill you.
4. The same again switches it off.

Confirmed: tried in the emulator, except switching it off, which is from the code.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F5`, `$F8`, `$F6`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Hidden switch in the pause

Pause the game and hold **A + B + Select + Start**: file 0 $6304 changes one instruction of the program at $7961 between `LDA` ($AD) and `RTS` ($60). With `RTS` the routine at $7961 ends at once.

That routine compares your position with the objects around you (`$0501`, `$0503`, `$0520`), so without it **nothing hits you any more**. Doing it again switches it back.

### Read again in the code (26 December 2026)

File 0 $62EA: Start sets the pause (`$BE` bit 0). The buttons are compared only at the moment when Start **ends** the pause; then the held buttons `$F7` must be exactly $F0. Holding all four at the first Start does nothing.

$7961 is called from $7561 and $8280. It is the contact test that sets `$0623`, the death of the player.

To test: Start, hold A+B+Select, Start: `$7961` = $60 (normally $AD). A second time: $AD again. With $60, `$0623` stays 0 when an enemy touches you.

Seen in MesenCE (26 December 2026): pause, A + B + Select held, Start: `$7961` = $60. Then the same walk to the right for 650 frames with and without the switch: with it 3 lives were left, without it 2. Switching it off again was not tried.
