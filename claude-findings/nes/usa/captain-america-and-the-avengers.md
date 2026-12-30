# Captain America and the Avengers (U)

Captain America and the Avengers (USA).nes

- MD5: 76905612c3d2274a7bd8065783db93f3
- SHA1: f09cd3f40248f97f7f3a71b2ee0d5f8fabd30a50
- SHA256: e406404b5c75d7de2b56a911eae6396901f05234b908b984bd0c27f1a76fbd9a

## Secrets

Both secrets are entered with **controller 2** on the map screen, and both need the right number of crystals.

### Full power for both heroes

1. Collect crystals with **Captain America** until he has exactly **77**.
2. In a stage press **Start**. The screen with CHANGE and RETURN comes. There hold **Up** on controller 2 and tap **A** 15 times.
3. Then hold **Down** on controller 2 and tap **B** 15 times.
4. Both heroes now have the highest level.

Confirmed: tried in the emulator.

### Invincible

1. Do the code above first.
2. Let **Hawkeye** have exactly **7** crystals, and Captain America still 77.
3. On the same screen hold **Down** on controller 2 and tap **B** 16 times. Hits no longer take any energy.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E1DE, RESET $E000, IRQ $D79B.

Status: **from code; tests in MesenCE are noted below.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $E1A2. Buttons in `$36`, `$05`, `$37`, `$67`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Open map

On the map (while `$03DD` = $4D) the presses are counted in `$05FC`: **Up + A** adds 1 and **B** adds 16. When the count is $FF - for example B 15 times and Up + A 15 times - bank 7 $DF9D sets `$05FB`, `$03D7` and `$03D8` to 3 and all places can be reached. (Wrong, see below: these are the levels of the heroes.)

If you do it again while `$03DE` = 7, `$E1` becomes $FF. Bank 5 $B86D then skips a check for the player, probably damage.

### Other places with more than one button

- bank 7 $DFAC: `lda 37; and #08; beq DFE8; lda 37; and #80; beq DFE8; inc 05FC; rts`
- bank 7 $F15B: `lda 67; cmp #E8; bne F194; inc 68; lda 03F6; bmi F17A; lda 68; cmp 03F6` (A + B + Select + Up)
- bank 4 $9E91: `lda 04DD,x; cmp 67; beq 9EDE; cmp #08; bcs 9EB1; cmp 67; bcs 9EC0; clc`
- bank 4 $BE02: `lda (5D),y; cmp 67; beq BE2C; dey; bne BE27; lda 05D1; clc; adc #0F`
- bank 6 $A3A4: `lda 03D9,y; cmp 67; beq A3B9; clc; adc 68; cmp 67; beq A3B6; bcc A3B6`

### Read again in the code (26 December 2026)

Corrections:

- `$37` is **controller 2** ($E1A2: X = 1 is read into `$06`; $E1BA `lda $06; and #$CF; sta $37`). Controller 1 is `$36`.
- The second button is **Down + B** ($DFA9 `and #$04` leads to $DFBC `and #$40`), not B alone.
- `$03D7` and `$03D8` are not places on the map. They are the levels of the two heroes, 0 to 3 (bank 6 $A35A raises them after 100 crystals; $C1C2, $B76B use them for the strength). `$03DD` and `$03DE` count the crystals, 0 to 99 (bank 6 $A34E). The first is Captain America, the second Hawkeye (index `$A8`).
- So `$03DD` = $4D means 77 crystals. $DF96 is called on the map screen ($EE67).

A count is made whenever `$37` differs from the frame before (`$39`) and has the two buttons: with the direction held, every tap counts once. `$05FC` = $FF needs 15 x $10 + 15 x 1. The check for $FF is made only after Down + B, so the last tap must be a **B**: do the 15 times Up + A first, or tap in any order that ends with Down + B. (The number is one byte: more taps go past $FF.)

`$E1` = $FF: bank 5 $B86D skips the subtraction from the energy `$03D9,y`. `$05FC` is not set back to 0 after the first time: for the second time you need $FF again, which is 256 counts more - or 16 times Down + B, which adds 256 and gives $FF again.

To test: map, `$03DD` = $4D; Up + A x15 (`$05FC` = $0F), Down + B x15: `$05FC` = $FF, `$05FB` = `$03D7` = `$03D8` = 3. Then `$03DE` = 7 and Down + B x16: `$E1` = $FF.

Seen in MesenCE (26 December 2026): $DF96 does not run on the map of America but on the pause screen (Start in a stage, CHANGE / RETURN). `$03DD` was set to $4D by hand (x 77 on the screen). Up + A 15 times: `$05FC` = $0F; Down + B 15 times: `$05FC` = $FF, `$03D7` = `$03D8` = 3.

Seen in MesenCE (26 December 2026): on the same pause screen, `$03DE` set to 7 by hand, Down + B 16 times: `$E1` = $FF.

Seen in MesenCE (26 December 2026): the same steps in the first stage twice. With `$E1` = $FF (written by hand, the value the code gives) the energy `$03D9` stayed at 8; with `$E1` = 0 the shots of the enemies took it down to 7 and 5. That the code itself sets `$E1` = $FF was seen before.
