# Apple Town Monogatari - Little Computer People (J) (disk)

Apple Town Monogatari - Little Computer People (Japan).fds

- MD5: c42c80473bc48503643448e21f3cd794
- SHA1: 961124e9c20f9194b88e7ebfc5e2028b4287b832
- SHA256: de2d85e94e11dd5df0f6bc8e7eea925667a40ce8e689d10c12ce9f609d9462e2

## Secrets

All of these work while you watch the house. "Microphone" is the one in controller 2.

### Two more commands

1. Close the menu and press on controller 2: **Up 20 times, Down 20 times**.
2. The menu now has two more pictures. One makes the colours flash, the other makes the person and the pet do a show with music.

Not tried yet: this comes from reading the game's code.

### Small surprises

| What to do | What happens |
|---|---|
| controller 2: **A 15 times, B 15 times** | something blinks in 20 places |
| controller 2: **B 5 times** | a small picture changes |
| controller 1: **Select 13 times, then Right** | a small thing appears |
| make 8 short noises into the microphone | something flies to and fro |
| noise and **A** on controller 2 | the house shakes |
| noise and **B** on controller 2, person on the stairs | the person seems to fall |
| controller 2: **Left**, pet on the top floor | the pet leaves something |

Not tried yet: this comes from reading the game's code.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **from code.** Nothing was run.

Buttons: `$FE` controller 1, `$FF` controller 2, `$FD` microphone. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

File BANZAI: $820D (`$7DC9` = 1, icons $81FD and $771A), $84B1, $8487, $8514, $842C, $8284, $8306. Also $8322 (Up on controller 2 draws tiles while `$3C` = 5) and $6CA1 (A + B + Up in a scene that is not known).
