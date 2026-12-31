# Dig Dug II (J)

Dig Dug II (Japan).nes

- MD5: 0b535a73a18f7e0d591e770f722b792b
- SHA1: 50d5486880a21776b332ba933df4f0c03aa91b2e
- SHA256: 75f2f1033c3bfc24ea21c4525d2562ac6ab8b7210620fb9ebb20a1d47038e019

## Secrets

### Choose any round

1. Press **Start** on the title screen, so that the menu 1 PLAYER / 2 PLAYERS is active.
2. Press **A + Select + Start** together, all in exactly the same moment. Holding A first does not work.
3. Choose a round from 1 to 72 with **Up** and **Down**.
4. Press **A** or **B** to start.

Confirmed: tried in the emulator. (Round 4 was chosen.)

### Lives never run out

1. Start at **round 15** with the code above.
2. Score exactly **200** points with player 1.
3. Lose every life.
4. While the game over screen is shown, hold **A** on controller 1 and **B** on controller 2, and nothing else.
5. In the next game you never lose a life.

Not tried yet in this version: the same code is in the game, and it works in the American version.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $A749, RESET $A52D, IRQ $A52D.

Status: **from code, compared with the American version, and run in MesenCE.**

Pad routine: the controllers are read at bank 0 $A8CC. Buttons in `$2D`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

$E91B: new buttons exactly $0D set `$05F2`/`$05F3` to $47 (71). $E729-$E750: round `$0259` = $0E, score 200, pad 1 = $01, pad 2 = $02 raise `$05F4`, and $BDFD, $C6C3 and $D0C9 then take no life. See the [American version](../../usa/a-e/dig-dug-ii-trouble-in-paradise.md).

Seen in MesenCE (26 December 2026): `$05F2` = $47, three presses of Up gave ROUND 4, A began it.
