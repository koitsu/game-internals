# Rad Racer 2 (U)

Rad Racer II (USA).nes

- MD5: 1d730af50e59f93b2df480735aa856eb
- SHA1: 5679a384aab6e5331df98ba2bd4693f8d10762b7
- SHA256: 309585189fff15b3193249340ea5a8f53c009d1033b0a4b407439bb1ac123ae2

## Secrets

### Start on any course

1. On the title screen press **B** once for every course you want to skip. Three presses start on course 4, seven on course 8. Nothing on the screen shows the number.
2. Hold **Up + Left** and press **Start**.

(In the first [Rad Racer](rad-racer.md) it is Up + Right.)

Confirmed: tried in the emulator.

### Drive in the dark

The road, the sky and the hills are black. You see only the car and a few signs. It lasts for one course.

1. On the title screen press **B 8 times**.
2. Press **Start** for course 1 in the dark.
3. For another course press B more often and hold **Up + Left** with **Start**: 9 times is course 2, and so on up to 15 times for course 8.

Confirmed: tried in the emulator with 8 presses. The other numbers come from reading the game's code.

### Continue

1. After a game over the map is shown. Press **Start** once to leave it.
2. On the title screen hold **A** and press **Start**. You begin on the course you had reached.

Confirmed: tried in the emulator. (The course was set there by hand.)

## Technical details

Mapper 4, 4x16K PRG, 8x8K CHR. NMI $F68C, RESET $F2A9, IRQ $C147.

Status: **from code; the course select, the dark course and the continue were run in MesenCE.**

Pad routine: bank 3 $F203, controller 1 only, held buttons in $2B.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: start on any course

On the title screen ($C22F):

1. Press **B** once for every course you want to skip (7 presses = course 8). Nothing on the screen shows the number.
2. Hold **Up + Left** and press **Start**.

(In the first Rad Racer it is Up + Right.)

Seen in MesenCE: three presses of B start on STAGE 4, MONUMENT VALLEY.

### Secret: drive in the dark

If B was pressed **8 to 15 times** before Start, the first course is dark: $C26C keeps bit 3 of the number of presses in $0F, and $F615 then overwrites most of the background colours with black. It lasts for one course only ($F631 clears it). It works with or without Up + Left. With Up + Left, 8 presses = course 1 in the dark, 9 = course 2 in the dark, and so on to 15 = course 8. After 16 presses the count starts again at 0.

Seen in MesenCE: after eight presses the road, the sky and the hills are black. Only the car and a few signs can be seen.

### Secret: continue

Hold **A** and press **Start** on the title screen after a game is over. You start on the course you had reached ($C262). Without A the course is set back to 1.

After a game over the map is shown first. Press Start once to leave it; the title comes after that.

Seen in MesenCE: with course 4 set by hand, A + Start begins on STAGE 4, MONUMENT VALLEY. Start alone begins on stage 1.

### Other checks

| Where | Buttons | What it does |
|---|---|---|
| $ED14 to $ED56 | Select, Start | Choice of music |
| $F3CE | Start | Pause |
| $C33F | Up | Turbo at high speed |
| $C843, $C857 | Down, A | Brake, accelerate |

### Reset

$F2A9 starts over. No warm-boot check.
