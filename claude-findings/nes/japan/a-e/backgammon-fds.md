# Backgammon (J) (disk)

Backgammon (Japan).fds

- MD5: 2871cd7407ee20e381c4a990ded167e2
- SHA1: 00f0eff173d1ba63232e2f1236c69872f5b2a7b9
- SHA256: bbb3b42bbb159141e2cdb05b28f2a8564f617914b84a2ed1cb87d2f7ae7973ab

## Secrets

### Test mode

You need two controllers.

1. On the title screen press on controller 2: **A, A, A, Up, Right, B, Down, Up**.
2. Start. On the menu press on controller 2: **Down, Left, Right, Right, B, A, A, Down**.

Now these work:

- **The computer plays both sides:** hold **Right** on controller 1 when you choose in the menu.
- **Choose the dice:** the player whose turn it is holds exactly **A + Down + Right** when the dice are rolled. Both dice show 6. Let go: **Right** changes the first die, **Down** the second, **A** or **B** ends.
- **Change the dice and the pieces:** hold exactly **Up + Left** on controller 1 when the dice are rolled. Then hold **A** or **B**: **Left** and **Right** change the die, **Down** takes a piece, **Up** puts it down. **Start** leaves when no piece is left in the hand.
- **Start again:** exactly **A + B + Up + Left** on controller 2.

Confirmed: tried in the emulator.

### Names of the makers

This needs the test mode too.

1. Win the TOURNAMENT. With the test mode you can also hold **A** on controller 2 there: the ending comes at once.
2. Wait until the certificate (表彰状) is complete, then wait 3 more minutes. Do not touch controller 1: any other button ends the certificate.
3. In the next 30 seconds hold exactly **A + B + Right** on controller 2. Then press **A + Select + Down + Left** on controller 1, all four together.

A list with the title STAFF appears, with the names of six people.

Confirmed: tried in the emulator. The clock was set forward by hand there, so the 3 minutes come from reading the code.

## Technical details

Famicom Disk System image, 1 side. No mapper.

Status: **read in the code; confirmed in MesenCE.**

Buttons: `$24`/`$25` held, `$26`/`$27` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

File 2 (BG-MAIN): lists $A37C and $A384, checker $A364, result `$6000` = 1. Uses: $A40E, $8A9C, $7004, $8198, $7687; in the tournament $640D and $641B (controller 2: A ending, directions the round). File 6 (BG-FINAL) $AC33: the names, text $AE5A.

### Emulator notes (December 2026)

- Both lists entered on controller 2: `$6000` = 1.
- Right held at DEMONSTRATION / MATCH PLAY: `$40` = 1, the computer moves for both sides.
- A + Down + Right held on both controllers: $7012 runs, `$056E` / `$056F` = 6, 6; then Right gives 1, 2 and Down gives 1. It listens to the controller of the side on turn (`$42`).
- Up + Left: $81A3 runs the editor at $B9E5; `$46` changes with A + Left / Right, `$034C` counts the pieces in the hand.
- A + B + Up + Left on controller 2: back to the title.
- Names ($AC27): only while `$4C` = 3 and `$4B` < 1E. `$4B` counts seconds and `$4C` minutes, so this lasts 30 seconds.

Seen in MesenCE (31 December 2026): test mode, TOURNAMENT, A held on controller 2: the certificate came. `$4C` / `$4B` were set to 2 / 39 by hand. With the buttons $AC44 ran and the list came: TOSHIYUKI NAKAMURA, TADASHI INUI, NORIAKI TERAMOTO, MAKOTO NAKAYAMA; the last two, MAYUMI MORITA and YUKA BANBA, were read from the text in the file.
