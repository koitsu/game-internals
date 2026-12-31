# F-1 Sensation (J)

F-1 Sensation (Japan) (En).nes

- MD5: 4d72edcb705859c45d6699d6a76ceaa3
- SHA1: fd3f581e9be6d53449366566b13f48d41b7139c5
- SHA256: cdd591beadb564911486a1b64f5167d3563321a59bb211e119ee234788f18cb2

## Secrets

Some of these change three values of the car, probably its condition. What they are called is not known.

### A better car

1. In a race press **Start** to pause.
2. Press **A, B, A, A, A, B, A, A**.

From the next race on the three values begin at 20. In the GRAND PRIX they are 10 or less. **A, B, A, B** in the pause switches it off. The name **BEST** for the player does the same.

Partly confirmed: the game accepted the buttons in the emulator. In FREE RUN the values are 20 anyway; the difference in the GRAND PRIX comes from reading the code.

### Better during the race

In the pause hold **B + Select** and press **A** many times. About one press in eight counts and makes the three values one better, up to 20.

Confirmed: tried in the emulator in the GRAND PRIX. The values were set to 5 by hand; after about 30 presses they were 20.

### Top speed at once

In the pause hold **A + Up** and press **Start** to go on.

Confirmed: tried in the emulator. A car that stood still drove at 278 km/h at once; without Up it stayed at 0.

### The Konami code

**Up, Up, Down, Down, Left, Right, Left, Right, B, A** in the pause plays a sound and does nothing else, as far as we can see. The names KONAMI and MOAI also play a sound.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FB99, RESET $FA95, IRQ $00E3.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$4A` held, `$48` new, `$F8` new for the codes. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Pause codes: bank 1 $9BF7, tables $9C3D, $9C48, $9C4D; `$7A5B` = 3, 0 or 1. Used at $DAE9 (`$AC`-`$AE` = $14) and bank 3 $BC64. Nothing uses the value 1.
- Names: bank 4 $B09F, table $B0D7.
- B + Select + A: bank 1 $9BD4, counts when `$23` and 7 is 0.
- A + Up: $D99D, `$B2` = $FF.

Seen in MesenCE: `$7A5B` = 3 in FREE RUN.

Seen in MesenCE (30 December 2026): GRAND PRIX, round 1, qualifying. `$AC`-`$AE` are $14 there also without a code, so the code A, B, A, A, A, B, A, A can only matter in the race itself. A + Up + Start: `$B2` = $D5 shortly after; with A alone $0A.
