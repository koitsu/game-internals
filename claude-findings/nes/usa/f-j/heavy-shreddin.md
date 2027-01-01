# Heavy Shreddin' (U)

Heavy Shreddin' (USA).nes

- MD5: d0cdfd847e1717f873f7184f4965b3d8
- SHA1: 7694351f21ac6bd0d5250be15ce7b1111d6a900e
- SHA256: 47f57b6f4ac93a2864b272e635b5e7ecb94a00345bf501a0d760ac5e414f7103

## Secrets

### 99 lives and free choice of the trail

1. On the title screen hold **A + B + Start + Left** for about half a second. A short press does nothing.
2. You have 99 lives instead of 4.
3. On the map **hold A** to move through the trails. The names change.
4. Press **Start** to begin the one you want.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $8003, RESET $FFCB, IRQ $82FF.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the controllers are read at bank 0 $AD02. `$26` = held buttons of controller 1, `$2C` = the same for the ride. Controller 2 (`$29`, `$2D`) is never used.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### 99 lives and stage choice

On the title screen hold **A + B + Start + Left** (`$26` = $D2): `$BF` becomes $FF and `$BE` becomes $63 (99).

- `$BE` = **99 lives** or tries.
- With `$BF` set, bank 0 $8462 lets **A** go through the six stages on the map (`$C3`), and $AD3E always says "you qualified".

Seen in MesenCE: the game starts with 99 instead of 4. Hold the four buttons for about a third of a second (20 frames worked); a short press (6 frames) did nothing. Not seen yet: the stage choice. Two short presses of A on the map did not change `$C3`; the code only looks at A every 16 frames, so A probably has to be held.

Seen in MesenCE (26 December 2026): the stage choice works too: **hold A** on the map (40 frames changed `$C3` by 2 or 3). The names of the trails change, and Start began the trail HARIKARI with 99 lives.

### Other places with more than one button

- bank 0 $83C2: `lda 26; cmp #D2; bne 83CC; ldy #FF; ldx #63; sty BF; stx BE; lda #00` (A + B + Start + Left)

Read again on 31 December 2026: the other places are the ride, the tricks, the pause and the map. No other code was found.
