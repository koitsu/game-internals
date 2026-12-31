# Alpha Mission (U)

Alpha Mission (USA).nes

- MD5: 639234927cf62e6c674a740570ca8cdd
- SHA1: 8c3486bf53f171efd3d64c1e24fbbdbd789be4c1
- SHA256: 5e4f90524bf1fe1b592f8f1b2d7150430962f7c5a170f769f192cdd5be552c78

## Secrets

### Continue after Game Over

What you get: the next game goes on in the stage where you lost, and you keep your score.

1. Lose your last ship, so that **GAME OVER** is on the screen.
2. Now use **controller 2**: press **A, B, Up, Down, B, A, Right, Left**. You have about 8 seconds. One wrong button starts the code over.
3. Wait for the title screen and press **Start** on controller 1.

The [Japanese version](../../japan/a-e/aso-armored-scrum-object.md) is the same game under the name ASO.

Confirmed: tried in the emulator. (The score and the stage were set there by hand. You should also keep equipment of your ship; that was not checked.)

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $815D, RESET $8042, IRQ $8293.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 0 $827C. held `$E1` (both pads together), new `$E3` (pad 1) / `$E2` (pad 2).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: continue

After Game Over, while the message is on the screen, press on controller 2 **A, B, Up, Down, B, A, Right, Left**.
The next game starts where you died, instead of at the beginning (bank 0 $934E, table $936C; $8336 then leaves the stage position `$29`/`$2A` and your ship's equipment alone).
Which equipment is kept I did not check.

The [Japanese version](../../japan/a-e/aso-armored-scrum-object.md) is the same game under the name ASO.

### Reset

No reset trick.

Seen in MesenCE (26 December 2026): controller 1 does nothing here, the code is read from controller 2 (`$E2` is pad 2 without Start and Select, $8264). The last ship was set by hand (`$DF` = 1) and lost normally. At GAME OVER `$29` = 5, `$2A` = 3, `$D9` = 1 and `$D2` = 2 were written by hand. With the code `$EC` = $80, and after the next Start `$29`, `$2A` and `$D9` were still there and the game began in other scenery. Without the code they were cleared and it began in the first area. `$D2` was 0 in both.
