# Star Wars - The Empire Strikes Back (U)

Star Wars - The Empire Strikes Back (USA).nes

- MD5: 8091f4d2818a52998dce845cf4dc85da
- SHA1: 3b672a315488d60a9ab44a314668f553e54f436f
- SHA256: 8ea5cbb22d3d948725dbee2b385026eeb1fc1ec8b8287ec121a4e15b204ade0c

## Secrets

### All powers, and stage skip

1. Press **Start** to pause, then press **Select**.
2. Within about a second hold **A + B + Select + Start + Right** together.
3. Let go and press **B, B, Start, A, B, Start, B, B**.
4. Press one more button:
   - **Start**: all special powers at once
   - **Select**: go to the next stage

If a button in step 3 is wrong, the code ends without any sign. Begin again.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 16x16K PRG, 32x8K CHR. NMI $FBD7, RESET $FB22, IRQ $FB60.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 15 $C1AB. held `$06`, new `$07`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: all powers and stage skip

1. Pause the game with **Start**, then press **Select**.
2. Within about a second hold **A + B + Select + Start + Right** together (bank 5 $B640).
3. Let go and press **B, B, Start, A, B, Start, B, B** (table $B6AC).
4. Now press one of these:
   - **Start**: all special powers at once ($B698: `$C7`-`$CB` and `$D6` become $FF),
   - **Select**: jump to the **next stage** (`$BE` + 1, after 9 it goes back to 0),
   - any other button: nothing.

If one of the eight buttons in step 3 is wrong, the code ends without a sign.

Seen in MesenCE (26 December 2026): the code then Start fills the power menu (`$C7`, `$C8`, `$D6` = FF); the code then Select goes to the next stage (`$BE` 0 to 1).
