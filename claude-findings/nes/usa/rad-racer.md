# Rad Racer (U)

Rad Racer (USA).nes

- MD5: 290050da1c45f29daed877c7e14330d9
- SHA1: 149e5c2d91261917ff1b99cf60305ca31de5daee
- SHA256: 0c7d74595ec8a6051197c88445c0307cc1b618fcf3c07a27ec7b6f12e931452e

## Secrets

All three codes belong on the **third screen**: the car on the road, before the game begins. The car radio there shows RAD RACER, PRESENTS and PRESS START. To get there, press **Start** on the title and **Start** again to choose the car.

### Start on any course

1. On the third screen press **B** once for every course you want to skip. One press is course 2, seven are course 8. The lights next to the tuner show the number.
2. Hold **Up + Right** and press **Start**.

If you start on a later course and finish course 8, you must drive on from course 1 before you see the ending.

Confirmed: tried in the emulator.

### See the ending at once

1. On the third screen press **B 60 times** or more (up to 255).
2. Hold **Up + Right** and press **Start**.

Confirmed: tried in the emulator.

### Continue

1. After a game over the third screen comes back. Hold **A** and press **Start**. You begin on the course you had reached.

Confirmed: tried in the emulator. (The course was set there by hand.)

## Technical details

Mapper 1, 8x16K PRG, CHR RAM. NMI $FF38, RESET $FE89, IRQ $FF5E.

Status: **from code; the course select, the ending and the continue were run in MesenCE.**

Pad routine: bank 7 $CF22, controller 1 only. Held $2E. Presses are counted: Start $32, Select $EA, B $34, A $33.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: start on any course

These codes belong on the **third screen**, the one with the car on the road, before the game has begun: press Start on the title, then Start again to choose
the car. There the car radio shows RAD RACER, PRESENTS and PRESS START. On the first two screens B is not counted.

1. Press **B** once for every course you want to skip (1 press = course 2, 7 presses = course 8). The lights next to the tuner show the number.
2. Hold **Up + Right** and press **Start**.

The code takes the number of presses modulo 8 ($CECA to $CEDC), so 8 presses is course 1 again. If you start on a later course and finish course 8, the game goes on with course 1 once more ($CACA) before it lets you see the ending.

Seen in MesenCE: three presses of B start on course 4, RUINS OF ATHENS.

### Secret: see the ending at once

On the same third screen press **B 60 times or more** (up to 255), then hold **Up + Right** and press **Start**. The game jumps to the ending ($CEE1, course number 8, `jmp $FB09`).

Seen in MesenCE: 60 presses open the ending with CONGRATULATIONS and SEE YOU AGAIN.

### Secret: continue

After the game is over the game returns to the third screen, the one with the car on the road. Hold **A** and press **Start** there. You start on the course you had
reached ($CEB7). Without A the course is set back to 1.

Seen in MesenCE: with course 4 set by hand, A + Start begins there. Start alone begins on course 1.

### Other checks

| Where | Buttons | What it does |
|---|---|---|
| $CE9D | Select | 3-D mode on/off, also during play |
| $C52F | A + Up | Turbo |
| $DAC7 | Down | Changes the music |
| Bank 5 $A01A | Select, Start | Choices before the title |

### Reset

$FE89 looks at $0102 and $0103. $36/$36 or $35/$35 means Reset was pressed while the game was running, and it then skips part of the opening. No secret there.
