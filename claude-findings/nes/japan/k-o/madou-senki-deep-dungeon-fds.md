# Madou Senki - Deep Dungeon (J) (disk)

Madou Senki - Deep Dungeon (Japan) (Rev 1).fds

- MD5: 88d9ab9ed750e198c6d0696a5ddb1f1d
- SHA1: 8cb17eaac59ba242a1c9d800598ed90caac59f07
- SHA256: 3fd6f40a545a70274a036a3453ccbc9fadaae24b0769d3886cbc54fa013fe610

Madou Senki - Deep Dungeon (Japan).fds

- MD5: d113a220a1d609c295e970802bfe0e96
- SHA1: 190081dd13f2677deee4c353389acc07fff9c3cd
- SHA256: a47ef4dabcea58976e07fa718f2dea3d63e6c0c22ae6f57d425166499f10c468

## Secrets

### Hit every time

In a fight, hold exactly **A + Right** on **controller 2** while you choose the attack. By the code your blow then always lands, and with a special result that looks like a critical hit.

Not tried yet: this comes from reading the game's code.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **from code.** Nothing was run.

Buttons: held `$F7`/`$F8`, new `$F5`/`$F6`. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Sure hit

File 14 $9608 `lda $F8; cmp #$81; beq $95DA`: skips the chance test at $9B2D; damage from `$72` x 1 to 4. The other Deep Dungeon games do not have it.
