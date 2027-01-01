# F-1 Sensation (J)

F-1 Sensation (Japan) (En).nes

- MD5: 4d72edcb705859c45d6699d6a76ceaa3
- SHA1: fd3f581e9be6d53449366566b13f48d41b7139c5
- SHA256: cdd591beadb564911486a1b64f5167d3563321a59bb211e119ee234788f18cb2

## Secrets

Some of these change the three bars **E**, **T** and **W** on the dashboard (probably engine, tyres and wing). They show how good the car still is.

### A car that never breaks

1. When the start lights are out, press **Start** to pause.
2. Press **A, B, A, A, A, B, A, A**.

The three bars are full at once and stay full, however often you hit the wall. **A, B, A, B** in the pause switches it off. The name **BEST** for the player does the same.

Confirmed: tried in the emulator in the qualifying of the GRAND PRIX. After the same drive along the wall the bars were still full; without the code E fell to half and T to nothing, and the car smoked. The name BEST comes from reading the code.

### Repair the car during the race

In the pause hold **B + Select** and press **A** many times. About one press in eight counts and makes the bars E, T and W one step better, up to 20.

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

Seen in MesenCE (30 December 2026): GRAND PRIX, round 1, qualifying. `$AC`-`$AE` begin at $14 there also without a code. A + Up + Start: `$B2` = $D5 shortly after; with A alone $0A.

Seen in MesenCE (31 December 2026): GRAND PRIX, qualifying, A held along the edge of the track. With the code `$7A5B` = 3 and $DAE9 put `$AC`, `$AD`, `$AE` (E, T, W) back to $14 all the time. Without it they were 0F, 09, 14 after 900 frames and 0A, 00, 14 later; another run ended with RETIRE. Entered before the start lights were out, the code was not accepted. From the code only: with `$7A5B` = 3 bank 3 $BC64 also gives the highest value (0A) for `$062E`-`$0633` when the next race is prepared.
