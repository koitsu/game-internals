# Koneko Monogatari - The Adventures of Chatran (disk)

Koneko Monogatari - The Adventures of Chatran (Japan).fds

- MD5: af8a32bc2eeca242a12b23c46c305f06
- SHA1: 572279ce975e9bf6114bc6e919e1820316022090
- SHA256: 2080dc087a5c24ab73dc1609b38e005a56f3a3f275ce2f6766496b97efae956e

## Secrets

The title codes work on the **second** screen: the one with the cat and PUSH START, which comes after you turn the disk to side B. In all codes except the first, let go of each button before you press the next one. **Start** ends the code.

### 99 lives

1. On the title screen hold **B**.
2. Press **Select** and keep it held.
3. Press **A** and keep it held.
4. Let go of **B**.
5. Press **Start**.

Normally you start with 5 lives.

Confirmed: tried in the emulator.

### Start further on

1. On the title screen press **A five times**.
2. Press a direction:
   - **Down**: part 2, SCENE 07
   - **Left**: part 3, SCENE 13
   - **Up**: part 4, SCENE 19
3. Press **Start**.

Confirmed: tried in the emulator.

### Save and load your place

Side B of the disk must be in the drive. The part and the scene are saved, but not your lives.

- **To save:** on the Game Over screen press **B, A, Up, Start**.
- **To load:** on the title screen press **B, A, Down, Start**.

After saving, the emulator stopped at a picture with flowers and had to be started again. Whether a real console does that too is not known.

Confirmed: tried in the emulator.

### Continue

1. On the Game Over screen press **B, A, Start**. You go on from the same place with 5 lives.

Confirmed: tried in the emulator.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **from code; all codes were run in MesenCE.**

Pad routine: the disk system BIOS reads the controllers. `$F5` new, `$F7` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

**The "title" for these codes is the second screen:** the one with the cat and PUSH START, which comes after you turned the disk to side B. The first
screen, SET B SIDE AND PUSH BUTTON, does not look at them.

The title and the Game Over screen store your presses at `$07BB` ($A0E7), up to ten of them. **Start ends the code.** Each press is stored together
with the buttons that are still held, so let go of each button before the next one, except in the 99 lives code.

### Secret: 99 lives

**Title: hold B, press Select, press A, let go of B, press Start** (list at file 1 $A142: 40 60 E0 B0). Keep Select and A held to the
end.

`$0704` becomes 99. Normally you start with 5.

Seen in MesenCE: `$0704` is 99 as scene 1 begins.

### Secret: start further on

**Title: press A five times, then a direction, then Start.**

| Direction | Start |
|---|---|
| Down | Part 2, SCENE 07 |
| Left | Part 3, SCENE 13 |
| Up | Part 4, SCENE 19 |

Seen in MesenCE: the part `$0705` and the scene `$0706` are set to 2 and 4, 3 and 7, 4 and 10. `$0706` counts pairs of scenes ($60C3), so 4 is
SCENE 07 on the screen, which I saw for part 2. The numbers for parts 3 and 4 follow from the same count. An earlier version of this file gave 4, 7 and 10 as
the scenes.

### Secret: save and load your place

- **Game Over: B, A, Up, Start** saves the place on the disk ($617F, $A072).
- **Title: B, A, Down, Start** loads it ($60FD, $A087).

Side B of the disk must be in the drive. The part, the scene and `$0707` are saved, not the lives.

Seen in MesenCE, with part 2 and scene 5 set by hand before Game Over: the three values are written to the disk. After a new start, the title code brings
them back, and Start begins at SCENE 10 with 5 lives. Without the code it begins at SCENE 01. After saving, the emulator stayed on a picture with flowers and I had to
start again; I do not know if a real disk system does that too.

### Secret: continue

**Game Over: B, A, Start** ($6190). You go on from the same place with 5 lives.

Seen in MesenCE, with the lives set to 1 by hand to get to Game Over quickly: `$0704` becomes 5 and scene 1 begins again. With Start alone it does not.
