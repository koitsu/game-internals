# Cadillac (J)

Cadillac (Japan).nes

- MD5: 65c4a7c351264de113d5893f517d5f31
- SHA1: 9601b823c47870e572a519f7cdd2bfa7ac2cab9e
- SHA256: 12decf5185b832144c01e6619f07ac06d564783e45ac2989fac7623db641181a

## Secrets

### The same cards every time

You need two controllers.

1. In the first menu choose the last line, the one for the level of the game.
2. On **controller 2** hold **B** and press **Up, Right, Right**. The background turns pink. Leave with **A** on controller 1.
3. Start a game for one or two players and hold **A** on **controller 2** while the cards are shuffled.

The cards now always come in the same order, which the makers prepared. It begins 10, jack, jack, 10, 10, 9, queen, queen, 9, 9, 7, 6. Then come the four kings and the four aces, one after the other.

Confirmed: tried in the emulator with one and with two players.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $C192, RESET $C100, IRQ $C19D.

Status: **from code; run in MesenCE.**

Buttons: `$17`/`$18` new, `$19`/`$1A` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Bank 1 $C2CE: with B held on controller 2, Up sets `$05FE` to $22, Down adds $17, Left $0B and Right $2D; $C31D wants $7C (`$40` = $34, the colour). $D3CC: A on controller 2 and `$05FE` = $7C copy 52 cards from bank 0 $A2D8 to `$0505` ($DC8C). This is only in the branch with `$30` of $10 or more; in both kinds of game `$30` is $B5 there.

In a card the low digit is the value (1 = ace, 13 = king) and the high digit the suit.

### Emulator notes

Nothing was set in RAM. `$05FE` = $7C and `$40` = $34 after the buttons. With A held on controller 2, $DC8C ran and `$0505` began 1A 2B 3B 2A, as at $A2D8; the first cards on the table were 10, jack, jack. Without A held $DC8C did not run and the cards were mixed (13 38 3B 0D).
