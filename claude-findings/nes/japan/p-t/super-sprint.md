# Super Sprint (J)

Super Sprint (Japan) (En).nes

- MD5: 3b52e6f86be29a3b9116b3dc018e591a
- SHA1: e24b17114dcf725436eb307a6349b460b11d36b2
- SHA256: eea3b83ed7a2f8a81187393fffb1749fc3e854c5909e9dfa3cfcbb402c6fea22

## Secrets

### Endless continues

Hold **A and B** on controller 1 while you switch the game on.

You can continue as often as you like: press **B** when the board says "game over". Normally you can do this only nine times. It must be a real power-on. After a reset the game remembers how it was switched on.

Confirmed: tried in the emulator, with the number of continues that were left set to the last one by hand.

## Technical details

Mapper 4, 4x16K PRG, 8x8K CHR. NMI $DF8F, RESET $F898, IRQ $F8FC.

Status: **read in the code; tried in MesenCE.**

Buttons: `$D0`, `$D1`. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

- $F8BA (RESET): `$0314`-`$0316` hold the letters WEH while the RAM is still good. If they are missing, $F8D6 writes them and reads the controller. With exactly A and B held (`$D0` AND 0F = 03), `$0316` becomes 49 (I) instead of 48 (H). Both are accepted after a reset.
- $F9D6: before a continue, `$035E` (0A at the start, $D058) goes down by one, unless `$0316` = 49. At 0 the game goes back to the title ($EB0B).
- $F9E7: with 49 the player screen gets some extra tiles (B0 and up).

### Seen in MesenCE

`$0316` = 49 with A and B held at power-on, 48 without. Holding them only during a reset changed nothing.

Seen in MesenCE (31 December 2026): `$035E` = 1 by hand, then a lost race. B on the "game over" board started the race again with `$0316` = $49 ($EB77 ran, `$035E` stayed 1). With $48 `$035E` became 0, $EB0B ran and the title came.
