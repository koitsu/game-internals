# Ikari III (J)

Ikari III (Japan).nes

- MD5: 924c1646e44ff92115f1c0c790255b3f
- SHA1: fe5c6e7a554d201b4ea35720437927123078c62e
- SHA256: 76aa4a5d88d8adefb25ff95684890865fc89d85d2b1e1b73c17085defed22c43

## Secrets

### Join a one-player game, or come back after your last life

1. One player must be playing.
2. The other player holds **A + Up + Right** on their own controller, and nothing else.
3. They appear in the game with 3 lives and a score of 0. This works for a second player in a game that was started for one player, and for a player who has lost all lives in a game for two.

Confirmed: tried in the emulator, for a second player who joins a one-player game.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C048, RESET $C000, IRQ $C0C4.

Status: **from code, not yet run.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $C136. Buttons in `$2D`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Come back after your last life

When a player is out of the game, hold **A + Up + Right** (`$2D,x` = $89) while `$AA` = 0: bank 7 $CC6B gives that player 3 lives again (`$043A` = 3) and puts them back in.

### Other places with more than one button

- bank 7 $CC6B: `lda 2D,x; cmp #89; bne CC80; lda #03; sta 043A,x; lda #01; sta 7F; jsr C95B` (A + Up + Right)

### Read again in the code (26 December 2026)

Bank 7 $CC67 is called in every frame (from $C33D and $C342) for a player who is out (`$0400,x` bit 7). The held buttons `$2D,x` must be exactly $89 and `$AA` = 0.

`$AA` = 1 is set at bank 6 $86F5 and $8739 (nobody left, or the demo) and at bank 7 $CAFC. So it does not work when both players are out.

To test: two players, player 2 out, controller 2 A + Up + Right: `$043B` = 3.

Seen in MesenCE (26 December 2026): a game for one player, then A + Up + Right held on controller 2: `$043B` = 3 and a second soldier with his own energy bar appeared; Left on controller 2 moved him. With only A held nothing happened. Coming back after the last life in a game for two was not tried; it is the same check in the code.
