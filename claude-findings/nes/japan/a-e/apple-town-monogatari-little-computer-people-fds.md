# Apple Town Monogatari - Little Computer People (J) (disk)

Apple Town Monogatari - Little Computer People (Japan).fds

- MD5: c42c80473bc48503643448e21f3cd794
- SHA1: 961124e9c20f9194b88e7ebfc5e2028b4287b832
- SHA256: de2d85e94e11dd5df0f6bc8e7eea925667a40ce8e689d10c12ce9f609d9462e2

## Secrets

All of these work while you watch the house. "Microphone" is the one in controller 2.

### Two more commands

1. When you see the inside of the house, press on controller 2: **Up 20 times, Down 20 times**.
2. The menu opens, and its last two pictures, the heart and the note, have changed into **!** and **?**. By the code, one makes the colours flash and the other makes the person and the pet do a show with music.

Partly confirmed: in the emulator the menu changed as described. Choosing ! and ? with A showed nothing, so what they do comes only from reading the code.

### Small surprises

| What to do | What happens |
|---|---|
| controller 2: **A 15 times, B 15 times** | the toy rabbit from the shelf pops up in 20 places |
| controller 2: **B 5 times** | a small picture changes |
| controller 1: **Select 13 times, then Right** | a picture of a flower appears in the empty frame on the wall |
| make 8 short noises into the microphone | something flies to and fro |
| noise and **A** on controller 2 | the house shakes |
| noise and **B** on controller 2, person on the stairs | the person seems to fall |
| controller 2: **Left**, pet on the top floor | the pet leaves something |

Partly confirmed: in the emulator a second rabbit appeared after the first two, and the flower after Select and Right. The others come from reading the code; nothing was seen after the noises.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **from code; the menu code and two of the small surprises were run in MesenCE.**

Buttons: `$FE` controller 1, `$FF` controller 2, `$FD` microphone. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

File BANZAI: $820D (`$7DC9` = 1, icons $81FD and $771A), $84B1, $8487, $8514, $842C, $8284, $8306. Also $8322 (Up on controller 2 draws tiles while `$3C` = 5) and $6CA1 (A + B + Up in a scene that is not known).

### Emulator notes (December 2026)

- To get into the house: start with side A, wait for the speech bubble that asks for side B, turn the disk. It takes about two minutes.
- Up x20, Down x20 on controller 2: `$7DC9` goes to 1 and the menu code raises it to 3; the icons change.
- A x15: `$8511` = 0F. A second rabbit stood on the left. Select x13, Right: the flower was in the frame, which is empty otherwise.
- ! and ? chosen with A: `$855E` and `$D13D` stayed 0 and nothing was seen for 1,100 frames. Perhaps the person must be in a certain place.
- 8 noises 40 frames apart: `$D124` reached only 7 when it was read; nothing was seen.
