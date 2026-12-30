# Arkanoid (J)

Arkanoid (Japan) (En).nes

- MD5: 938bdfa998998d36acf2e2dd8fa737d7
- SHA1: d8c083039d7aa8b3525276bce0ee238ce4a3cf05
- SHA256: 27aa7a13ecdf13311cf982f35fd2d2949f9956ef34d97d8abd1311052dc49036

## Secrets

### Continue

1. After the game over wait for the title screen. Do not press Reset.
2. Hold **A + B** and press **Select** five times.
3. Press **Start**.

You go on in the round that you had reached, with 3 lives and no points. It works up to round 33.

Confirmed: tried in the emulator.

### Skip a round

This works in rounds 1 to 15.

1. When a round begins, the ball sits on the Vaus. Hold **Start** already before that.
2. Now press **A** as well and hold both. The round is over at once.

If you press Start while the ball is flying, the game only pauses.

Not tried yet: this comes from reading the game's code. It works in the American version.

## Technical details

Mapper 3, 2x16K PRG, 2x8K CHR. NMI $80A0, RESET $8000, IRQ $809B.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$00` held, `$01` previous. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Continue: bank 0 $9C9E: exactly A + B + Select held with Select new counts in `$0132`; five or more are needed when Start is pressed. The round is kept in `$21` (player 2: `$24`) until Reset. Highest round allowed: 33.
- Round skip: $8668: `$00` = $90 (A + Start) while the round number `$1A` is below $10.

Seen in MesenCE: with `$21` set to 9 by hand the code started round 9. The round skip was not tried in this version.
