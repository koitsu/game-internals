# Wacky Races (U)

Wacky Races (USA).nes

- MD5: d4a7276cda69dd2d2fee8a736ed2bc6e
- SHA1: b784f3f000574172ea78ed0ca5bcf18490cd7e3b
- SHA256: dd1315c9f21f8c25ff46e7a1d6ad00ad097a35d46eacd6f144847044c7faabc9

## Secrets

### Start at the boss

1. On the title screen press **A, B, Right, Left, Right, Left, Down, Down, Up**.
2. Start the game. Instead of the stage you chose, you are in a cave, right at a boss.

Confirmed: tried in the emulator with A (HIP HOP) and B (SPLISH SPLASH). Both begin in the same cave. C (GO GO AMERICA) was not seen.

### Second jump in the air

1. During play press **Start** to pause.
2. Press **Up, A, B, Right, Down, Left**.
3. Press **Start** to go on.
4. Jump with **A** and press **A** again in the air. It works once in each jump.

The same code in a pause switches it off again.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F86E, RESET $F800, IRQ $E54A.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $FD36. new `$48`, held `$44`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret 1: a title code

On the title screen press **A, B, Right, Left, Right, Left, Down, Down, Up** (bank 1 $85B5, table $85E1). `$046A` goes up by one, and the game then starts with `$047D` = 3 instead of 0 ($ED2C).
`$047D` is the course that was chosen (A = 0, B = 1, C = 2); 3 is the cave with the boss.

Seen in MesenCE (26 December 2026): the title code is accepted (`$046A` = 1). What it changes was not seen.

Seen in MesenCE (26 December 2026): with the title code the first stage (A, HIP HOP) starts **in a cave with a boss** (a stone creature with a bear on it) instead of on the wooden fence, with the same presses otherwise. So the code takes you straight to the boss. Whether it does so in the other stages was not tried.

The pause code is accepted in play (`$046B` = $80). The extra jump in the air was tried once and could not be told from a normal jump.

Seen in MesenCE (26 December 2026): the pause code gives a **second jump in the air**, once per jump. Pause, enter Up, A, B, Right, Down, Left, go on with Start, jump with A and press A again in the air: Muttley jumped higher than the top of the screen. With the same presses but without the code he was already back on the fence.

### Secret 2: a code in the pause

During the pause press **Up, A, B, Right, Down, Left** (bank 7 $DB93, table $DBC9). It switches bit 7 of `$046B` on and off.
With it on, one more press of **A** is accepted at a place where it normally is not, once each time ($C8CD, $C9CA). From the code this looks like a **second jump in the air**.

Seen in MesenCE (26 December 2026): with the code, B (SPLISH SPLASH) also starts in the cave with the stone creature; without it, on a beach with a palm tree. For C the test ended before the stage began.
