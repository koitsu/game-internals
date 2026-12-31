# Ultraman - Kaijuu Teikoku no Gyakushuu (J) (disk)

Ultraman - Kaijuu Teikoku no Gyakushuu (Japan) (Disk Writer).fds

- MD5: bbd0ba54490bdbddf97ad6042f6205d2
- SHA1: 1c9e86b169562c4945cafc11b0a3f27f9ddd2944
- SHA256: d2d0828683d1e9daf11b11caeb12f59b3e46131a2fe9648c8cde63da87a8298b

Ultraman - Kaijuu Teikoku no Gyakushuu (Japan).fds

- MD5: 6416ca1ccb02a1608a38fba6c52b3df4
- SHA1: 46476bc8ca96321978a3266bcb0ee307ca22930f
- SHA256: d9b7d07b4b4b7913575ec3dc85cab6e1dd23a9924c3aa39293c16d9c4f3954ef

## Secrets

### Invincible

1. During play press **Select** to pause.
2. Press **Start 16 times**.
3. Press **Select** to go on.

For about 18 minutes enemies cannot hurt you. The game treats it like the item that protects you for a short time, but with a much longer time.

It works once: the game keeps counting, so the next time you need 256 presses.

Confirmed: tried in the emulator. The emulator showed that the protection was switched on after the 16 presses and stayed on. That enemies do no harm is from the code.

## Technical details

Status: **read in the code; tried in MesenCE.**

Buttons: `$56` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- File 10 $62D5: while the game is paused (`$0675`), Select ends the pause and $6323 counts each press of Start in `$0677`. At 10 (hex, 16 presses) `$0667` = 1 and `$0668` / `$0669` = FF.
- $7D76: `$0668` / `$0669` count down each frame, about 65000 frames; then `$0667` = 0.
- $83E8: the item sets the same `$0667`, with 1C / 02 (about 540 frames).
- $809B and other places do not call the routine for a hit ($7DB1) while `$0667` is not 0.

### Seen in MesenCE

`$0675` = 01, `$0677` = 10, `$0667` = 01; after the pause `$0667` stayed 01 and the timer went down.
