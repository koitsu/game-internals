# Tsuru Pika Hagemaru - Mezase! Tsuru Seko no Akashi (J)

Tsuru Pika Hagemaru - Mezase! Tsuru Seko no Akashi (Japan).nes

- MD5: cbc2726752423c11e800cabbe17339db
- SHA1: 3b867c752effc64996d8734b6f5482602193e65f
- SHA256: c9c3efe5edd093f43788dc6568d12dc5a59c61189c43d2cffb9f6da57f5eee9e

## Secrets

### Leftover: play with sounds

In some special scenes the screen is black except for a tall orange beam, and somebody rises out of the floor in it. Nobody can move then. For these two seconds controller 2 works:

- Hold **A + B** and press **Up** or **Down** to choose a sound and play it.
- Hold **A + B** and press **Left** or **Right** to choose the music.
- **A** or **B** alone changes two numbers that were probably meant for colours. Nothing on the screen changed in our tests.

Partly confirmed: tried in the emulator, where the game was made to go to this scene at once. The numbers changed and the routines for sound and music ran; we did not listen to the result.

## Technical details

Mapper 18, 8x16K PRG, 16x8K CHR. NMI $FBF0, RESET $FE29, IRQ $FE00.

Status: **read in the code; tried in MesenCE.**

`$041F`/`$0420` new, `$0421`/`$0422` held on controllers 1 and 2. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Bank 3 $BE8D (called only at $BAE8, in the loop $BAD0-$BB3B of the scene that starts at $BA4D): `$0420` new and `$0422` held buttons of controller 2. A changes `$29`, B changes `$21`; with both held Up and Down change `$32` (0 to 17), which goes to `$E0` (the sound), and Right and Left change `$48` (0 to 35), which goes to the music routine $D3D9.

Bank 7 $CC63 goes to this scene when `$04B5` (the number of the place) is $0C to $10.

Bank 0 $B776 waits until controller 1 holds exactly B + Up. The same two buttons are an ordinary move in the game (bank 7 $E062, $E757).

Seen in MesenCE (31 December 2026): the call at bank 7 $C032 was changed to `jsr $C122`, so that a new game went to place $0F. $BE8D ran for about 100 frames, `$41` from $B0 to $7E. B three times and A twice gave `$21` = 3 and `$29` = 2, with the same picture as without them; A + B + Right gave `$48` = 1 and $D3D9 ran; A + B + Up gave `$32` = 1. In place $10 the buttons worked in the same way.
