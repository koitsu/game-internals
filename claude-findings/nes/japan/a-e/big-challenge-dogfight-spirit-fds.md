# Big Challenge! Dogfight Spirit (J) (disk)

Big Challenge! Dogfight Spirit (Japan).fds

- MD5: 3f21a0db02254b54c37a44b2f4602b11
- SHA1: ea5151959eb237f8208b264536331b2b868b3c5a
- SHA256: 51e825895f0db3c791a48607381c7821e5243196b47064f119f3a14246a232da

## Secrets

### Continue after Game Over

1. When GAME OVER is on the screen, do not press Start; that leads to the title.
2. Press **B + Select** together. The mission begins again.

Confirmed in the emulator. (GAME OVER was set there by hand, in mission 1. That later missions also begin again at the same mission comes from the code.)

### Choose the mission

On the title screen (PUSH START) press one after the other:

**Up, Up, Up, Up, Left, Left, Left, Right, Right, Right, Right, Right, A, A, B**

A black page with **MISSION 1** comes. **Up** and **Down** choose mission 1 to 7, and **Start** begins. After a wrong button start again from the first Up.

Confirmed: tried in the emulator with mission 3.

### The makers of the game

On the title screen press **A + B + Select** at exactly the same moment. The picture moves up and shows the names of the makers (STAFF). Press the three together again to go back.

Confirmed: tried in the emulator.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F7`, `$F5`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Continue

On the GAME OVER screen (`$13` = 2, file 5 $8C4F) **B + Select** together sets `$27` = 1 and `$13` = 3, and the mission is loaded again; the number of the mission (`$11`) is not changed. Start sets `$10` = 0, the title.
An earlier version of this file said that the buttons end the mission in the air. That was wrong.

### Other places with more than one button

- file 4 $8C5F: `lda F7; cmp #60; beq 8C56; lda #F8; ldx #02; ldy #02; jsr EAD2; lda #70` (B + Select)

Seen in MesenCE (26 December 2026): with `$13` set to 2 by hand during mission 1 the words GAME OVER stood on the screen. B + Select set `$27` = 1 and `$13` = 3, and the flight began again. Without the buttons GAME OVER stayed. While flying the buttons do nothing.

### The two codes on the title

Title loop, file 4 $8230 to $82BC, with the new buttons `$F5`:

- The list at $965B is `08 08 08 08 02 02 02 01 01 01 01 01 80 80 40 FF`. `$3B` is the place in it. A new press that does not fit sets `$3B` to 0. At $FF the program goes to $83B1, the page for the mission: $8402 changes `$35` (0 to 6), and Start goes to $843C like on the title. File 2 $C3E1 adds `$35` to the mission `$11`.
- If the press does not fit and is $E0 (A, B and Select new in the same frame), `$43` = 1: the picture scrolls (`$42` up to $E0), and `$41` remembers which half is shown.

Seen in MesenCE (1 January 2027): with the code MISSION 1 stood on the screen, after two presses of Up MISSION 3 (`$35` = 2), and after Start the map with MISSION 3 (`$11` = 2). Control with A in the place of the fifth Right: the title stayed, `$3B` = 0. A + B + Select: the STAFF page, and back with the same buttons.

The other uses of the buttons are flying and shooting, the pause and the GAME OVER page. Controller 2 is not used.
