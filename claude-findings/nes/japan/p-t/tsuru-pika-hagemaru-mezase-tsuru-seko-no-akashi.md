# Tsuru Pika Hagemaru - Mezase! Tsuru Seko no Akashi (J)

Tsuru Pika Hagemaru - Mezase! Tsuru Seko no Akashi (Japan).nes

- MD5: cbc2726752423c11e800cabbe17339db
- SHA1: 3b867c752effc64996d8734b6f5482602193e65f
- SHA256: c9c3efe5edd093f43788dc6568d12dc5a59c61189c43d2cffb9f6da57f5eee9e

## Secrets

### Leftover: play with colours and sounds

By the code controller 2 works in the scene between two of the last stages, the one without any control for the player:

- **A** or **B** on controller 2 changes the colours.
- **A + B** held with **Left** or **Right** chooses a sound and plays it; with **Up** or **Down** it chooses the music.

Not tried yet: this comes from reading the game's code. Which scene it is exactly is not known.

## Technical details

Mapper 18, 8x16K PRG, 16x8K CHR. NMI $FBF0, RESET $FE29, IRQ $FE00.

Status: **read in the code.** Nothing was run.

`$041F`/`$0420` new, `$0421`/`$0422` held on controllers 1 and 2. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Bank 3 $BE8D (called only at $BAE8, in the scene that starts at $BA4F): `$0420` new and `$0422` held buttons of controller 2. A changes `$29`, B changes `$21`; with both held `$32` (0 to 17) goes to `$E0` and `$48` (0 to 35) to the sound routine $D3D9.

Bank 0 $B776 waits until controller 1 holds exactly B + Up. The same two buttons are an ordinary move in the game (bank 7 $E062, $E757).
