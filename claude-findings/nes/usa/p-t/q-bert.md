# Q-bert (U)

Q-bert (USA).nes

- MD5: 068cdc78f57cefbbe87c42d51180a116
- SHA1: 223f53b4f57cce7b855c010ed679459d3b802161
- SHA256: 91e80186d1ca638dcfd259706db07a74baf1fe304381b2de38a37118eac280cc

## Secrets

### Endless continues

You need both controllers. Hold all four buttons **before** the first page appears:

1. Hold **Select + Up on controller 1** and **B + Down on controller 2**, and nothing else.
2. Switch the console on, or press **Reset**. Keep holding.
3. When the page with the copyright text (MYLSTAR ELECTRONICS) is there, **let go of everything**.
4. While the page is still there, press **Left on controller 2**. Nothing shows that it worked.

Normally you can choose CONTINUE only 3 times after you lose all your lives. Now it never runs out. It works until you switch off or press Reset.

Confirmed: tried in the emulator. The number of lives was set to 1 by hand to lose quickly.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $CAF5, RESET $CA85, IRQ $CB52.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 1 $CC12, called twice from $CBDB and used only if both results are the same. Held buttons in `$32` (controller 1) and `$33` (controller 2), new ones in `$30`/`$31` and `$F5`/`$F6`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Endless continues

Reset starts with state 7 of `$18`, the copyright page; state 8 is bank 0 $8174, with three steps counted in `$90`:

- 0 ($817F): `$32` must be #$28 and `$33` #$44. Anything else leaves at once, so the buttons must already be held.
- 1 ($818E): waits until both controllers are released.
- 2 ($8199): waits for controller 2. If it is exactly #$02 (Left), `$07DB` = $80, otherwise 0.

The time of the page (`$3A`, `$3B`) goes on during this. After a game over, bank 0 $A2D0 takes 1 from the continues (`$07D6`, `$07D7` for player 2; 3 at the start) only if bit 7 of `$07DB` is 0. Bank 0 $81B8 also sets them to $FF on the title, but the start of a game writes 3 again.

Seen in MesenCE (1 January 2027): with the code `$07DB` = $80, both after Reset and at power-on. After a game over with the page CONTINUE A / GAME END B, `$07D6` was still 3. Control without the buttons of controller 2: `$07DB` = 0, and `$07D6` went from 3 to 2.

The other uses of the buttons are the title (Select, Start), moving, the pause, the choice of the controls, and the letters for the high score.
