# Zeruda no Densetsu - The Hyrule Fantasy (disk)

Zelda no Densetsu - The Hyrule Fantasy (Japan) (Rev 1).fds

- MD5: 18d20a07fd107d9db045451578914c94
- SHA1: 1429fbe3e62059994b6ff7c5e5e2a330831faf63
- SHA256: c6afbc7cebff86ba1793524ae633f5f7812f589975bd052807e17d170c52e74b

## Secrets

### Start with the second quest

1. Give your hero the name **ZELDA**. Only the first five letters count.

Confirmed: tried in the emulator.

### Save without dying

1. Open the item screen with **Start**.
2. Hold **Up + A** on controller 2.

Confirmed: tried in the emulator.

### Kill an enemy with your voice

1. In a dungeon look for the hopping enemy with long ears (Pols Voice).
2. Shout or blow into the microphone of controller 2. After a short time it dies. By the code all enemies of this kind in the room die together.

The American version does not have this, because its controllers have no microphone.

Confirmed in the emulator. (The dungeon and the enemy were set there by hand.)

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the disk system BIOS reads the controllers. `$F5`/`$F6` new, `$F7`/`$F8` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

This is the Japanese disk version of The Legend of Zelda.

### Secret: start with the second quest

**Give your hero the name ZELDA** (file 19 $C4B7, the letters are at $C45A). Only the first five letters count.

### Secret: save without dying

**Open the item screen with Start, then hold Up+A on controller 2** (file 2 $7612).

### Secret: the microphone

**Shout or blow into the microphone of controller 2 when you meet one certain enemy** (file 8 $C0BD). `$0518` counts each change of the
microphone; at 20 ($14) the game kills the enemy ($C165). It is meant to be used, but the American version has no
microphone.

Only enemy type $16 has this routine (the table of enemies is in file 2 at $9A06; an earlier version of this file said type $17, which was one too many). It moves by hopping ($C129-$C1C4). That fits the long-eared Pols Voice;
the name is from general knowledge, not from the code. The routine is loaded only for dungeons 3, 5 and 8 (the numbers inside the program; in the second quest these call themselves LEVEL-2, LEVEL-4 and LEVEL-7). Every enemy of this type looks at the same counter, so all of them in the room die together.

Seen in MesenCE (26 December 2026): a hero named ZELDA was registered. On the screen where you choose a hero this one has a sword beside the picture, the mark of the second quest. The game itself was started but not played further.

Seen in MesenCE (26 December 2026): on the item screen Up + A on controller 2 led straight to CONTINUE / SAVE / RETRY.

Seen in MesenCE (26 December 2026): with a hero named ZELDA, dungeons were entered by hand (`$10` = number of the dungeon, `$12` = 2) and the enemy was put there by hand (`$0350` = $16). In 3, 5 and 8 the routine at $C0BD ran and a long-eared enemy hopped about. With noise in the microphone `$0518` rose to $14, the enemy died and left a rupee. In the same runs without noise `$0518` stayed 0 and the enemy lived. In dungeon 4 the routine is not in memory.
