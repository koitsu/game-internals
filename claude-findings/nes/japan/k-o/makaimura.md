# Makaimura (J)

Makaimura (Japan).nes

- MD5: 8724d32fbac0b927ec5e650c7279b7da
- SHA1: f803298e3a8e8d4abe40aa00985bef0969537e65
- SHA256: b1ca53bc69a291b52e8c8f38415e118c3b10ac0ebbfb1cd72a408caadcc108e0

## Secrets

### Stage select

Do this on the title screen:

1. Hold **Right** and press **B** three times. Let go.
2. Press **Up**, then **B** three times.
3. Press **Left**, then **B** three times.
4. Press **Down**, then **B** three times.
5. Press **Start**.
6. On the map screen, **A** and **B** choose the stage.

In step 1 the A button works too.

Confirmed: tried in the emulator.

### Names of the makers after the ending

1. On the last page of the ending press **A, B, Up, Down, A, B, Left, Right** within about 5 seconds.
2. An extra page with the names of the makers appears.

Confirmed: tried in the emulator. (The ending was reached there by hand.)

Both codes are the same as in the [American version](../../usa/f-j/ghosts-n-goblins.md).

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C0F0, RESET $C008, IRQ $61E3.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $C292. held `$42`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Both codes are the same as in the [American version](../../usa/f-j/ghosts-n-goblins.md).

### Secret 1: stage select

On the title screen:

1. **Hold Right and press B three times** (A works too), then let go.
2. **Up, B, B, B**
3. **Left, B, B, B**
4. **Down, B, B, B**
5. **Start**

On the map screen A and B now choose the stage. Table $C608, check $C45B; `$A7` must be 15 ($D050).

### Secret 2: staff credits after the ending

On the last ending page press **A, B, Up, Down, A, B, Left, Right** within about 5 seconds (bank 1 $8721, table $87DD). An extra page with the names of the makers appears.

### Reset

RESET compares `$8B`/`$8C` with $14/$22 and then keeps part of the memory. No button is involved.

Seen in MesenCE (26 December 2026): the map screen appears and the text changes from STAGE 1 A to STAGE 1 C.

Seen in MesenCE (26 December 2026): the end of the second round was forced in memory (`$C2` = $0D at $D44B, `$AA` = 1, `$BF` = 1). On the page that ends with "RETURN TO STARTING POINT CHALLENGE AGAIN!" the code gave `$A7` = 8, and the page PLANNING HASSE AND FUJI ... PRESENTED BY CAPCOM came before GAME OVER. Without the code GAME OVER came directly.
