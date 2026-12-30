# Star Wars - The Empire Strikes Back (J)

Star Wars - The Empire Strikes Back (Japan).nes

- MD5: f8e22d02835090a7e7bb52097e694d94
- SHA1: 231c733080804979de078b03c74847e2e11753f7
- SHA256: 02646fd46702f083b328a679135741ebe587e67e948a5ab266cd8874de10ce4d

## Secrets

### All powers, and stage skip

1. Press **Start** to pause, then press **Select**.
2. Within about a second hold **A + B + Select + Start + Right** together.
3. Let go and press **B, B, Start, A, B, Start, B, B**.
4. Now press one of these:
   - **Start**: you get all special powers at once.
   - **Select**: you jump to the next stage.

If one button is wrong, the code ends without a sign.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 16x16K PRG, 32x8K CHR. NMI $FBF6, RESET $FB43, IRQ $FB81.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 15 $C1AB. held `$06`, new `$07`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: all powers and stage skip

1. Pause the game with **Start**, then press **Select**.
2. Within about a second hold **A + B + Select + Start + Right** together (bank 5 $B44D).
3. Let go and press **B, B, Start, A, B, Start, B, B** (table $B4B9).
4. Now press one of these:
   - **Start**: all special powers at once ($B483: `$C7`-`$CB` and `$D6` become $FF),
   - **Select**: jump to the **next stage** (`$BE` + 1, after 9 it goes back to 0),
   - any other button: nothing.

If one of the eight buttons in step 3 is wrong, the code ends without a sign.

Seen in MesenCE (26 December 2026): the code then Start sets `$C7`, `$C8` and `$D6` to FF; the code then Select goes to the next stage (`$BE` 0 to 1) and shows its opening scene. The five buttons must be held soon after Select; the text of the menu may still be appearing.
