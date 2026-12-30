# Dr. Chaos - Jigoku no Tobira (J) (disk)

Dr. Chaos - Jigoku no Tobira (Japan).fds

- MD5: 8df81dedb34cd7eb9a36a95ae1e67ece
- SHA1: 8f7a14369d99af1ae861bc5e8eaab25427c2e107
- SHA256: fa630b45fb3dde1f20096a7a9f8b1626989ed388ab75cffcd750ee2e0e06b013

## Secrets

### Leave the game from the pause

1. During the game press **Start** for the pause.
2. Hold **A + B + Select** on controller 1.
3. The game ends and goes back to the beginning, as if you had chosen END. It does **not** save.

Confirmed: tried in the emulator.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **from code, not yet run.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F7`, `$F5`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Leave the game from the pause

While the game is paused, hold **A + B + Select**: it jumps to $9DE0, the same place as the normal end at $89CD. It is a way to give up, probably to save. (Not so, see below.)

### Other places with more than one button

- file 3 $6248: `lda F7; and #E0; cmp #E0; beq 625C; lda F5; and #10; beq 6241; pla` (A + B + Select)

### Read again in the code (26 December 2026)

File 3 $6241 is the pause loop; `$63` must be 0. Held A + B + Select ($E0) jumps to $9DE0. The end menu ($89B2, `$E4` bit 0) goes to the same place for its second line, END. $9DE0 shows the message about the disk, loads the first files again and jumps to $C006, the start of the game. The choice to go on is $6020. So the guess "probably to save" above is wrong.

To test: pause, hold the three buttons: the disk message appears.

Seen in MesenCE (26 December 2026): in front of the house Start, then A + B + Select held: the message SET SIDE A came.
