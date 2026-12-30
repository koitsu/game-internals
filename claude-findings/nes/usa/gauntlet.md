# Gauntlet (Tengen and U)

Gauntlet (USA) (Unl).nes

- MD5: 76c54f9d529634f1d283905d2156de30
- SHA1: be8230b2bdf148e994d31c3ba666c6be933744bb
- SHA256: 9b2eef8cd63a579c1f248b77d1331328d75b041274448265ce4946f00006ea73

Gauntlet (USA).nes

- MD5: 970e6792d6776cd817f15e40e6e02319
- SHA1: 9c9593cfc6077ebc8cca736d81feda8a7e667df5
- SHA256: 1580e531d7a37bfab993b08129cdd679e89a214ebff43d78f879a2051503b713

## Secrets

### Restart the game

1. At any time, hold **A + B + Select + Start** on controller 1.
2. The game restarts, as if you had pressed Reset.

It is the same in both variations (Tengen and U).

Confirmed: tried in the emulator.

### Enter a password

This is not really a secret, because the game has a text that tells you. On the screen HOW MANY PLAYERS hold **A** and press **Start**.

Confirmed: tried in the emulator.

### Other secrets

No other secret button code and no special password was found. A colour editor of the developers is left in the game, but it cannot be opened.

## Technical details

Mapper 206, 8x16K PRG, 8x8K CHR. NMI $C16A, RESET $FF90.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: bank 7 $C353. `$9D`/`$9E` held for controllers 1 and 2, `$9F`/`$A0` the reading before.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Two variations were read. They play the same, and everything below is true for both, at the same addresses.

### Variation: Tengen

Tengen's own release. Mapper and vectors as above.

### Variation: (U)

Same mapper and vectors. All the code is the same. Only 107 bytes of screen data in bank 3 ($AE10-$AE62 and $BC00-$BC21) and
336 bytes of graphics differ from the Tengen version.

### Result: no secret codes found

- **A + B + Select + Start on controller 1** restarts the game, anywhere ($C39D). It acts like Reset.
- **Hold A and press Start** on the player select screen goes to password entry ($A0EB). This is not a secret: the
  screen itself says "TO ENTER PASSWORD HOLD A AND PRESS START".
- Passwords (bank 1 $AA4E) are checked with an exclusive-or checksum and limits on each value. No special
  words are compared.

### Cut-off: palette editor

Bank 6 $8003 is a developer's colour editor: Left/Right choose one of 32 colours, Up/Down change it, A leaves.
No code switches that bank in and calls it, so it cannot be reached.

### Other checks

| Where | What it does |
|---|---|
| Bank 1 $A0BA | Player select: Select, Up or Down switches one or two players |
| Bank 7 $C3BB | Attract mode plays recorded buttons; Start leaves it |
| Bank 1 $A567 and similar | Start pauses and leaves text screens |

### Reset

RESET compares `$018D` with $69 and skips one set-up step if it matches. No button check, no Reset counter.

Seen in MesenCE (26 December 2026): tried with the Tengen version, on the screen where you choose the hero: the game restarts.

Seen in MesenCE (26 December 2026): on the screen HOW MANY PLAYERS, A + Start opened ENTER PASSWORD.
