# Apple Town Monogatari - Little Computer People (J) (disk)

Apple Town Monogatari - Little Computer People (Japan).fds

- MD5: c42c80473bc48503643448e21f3cd794
- SHA1: 961124e9c20f9194b88e7ebfc5e2028b4287b832
- SHA256: de2d85e94e11dd5df0f6bc8e7eea925667a40ce8e689d10c12ce9f609d9462e2

## Secrets

All of these work while you watch the house. "Microphone" is the one in controller 2.

### Two more commands

1. When you see the inside of the house, press on controller 2: **Up 20 times, Down 20 times**.
2. The menu opens, and its last two pictures, the heart and the note, have changed into **!** and **?**. Go there with **Right** and press **A**.
   - **!** haunts the house: doors open and shut by themselves, and notes sound by chance.
   - **?** makes the girl and her pet walk through the whole house side by side, with music. It begins only when the girl has nothing else to do. In the first minutes of the morning she is busy, so you may have to wait.

Confirmed: in the emulator the menu changed and both commands worked. For ? the girl was made free by hand; how long you have to wait in a normal game was not measured.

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

Status: **read in the code; the menu code, its two commands and two of the small surprises were run in MesenCE.**

Buttons: `$FE` controller 1, `$FF` controller 2, `$FD` microphone. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

File BANZAI: $820D (`$7DC9` = 1, icons $81FD and $771A), $84B1, $8487, $8514, $842C, $8284, $8306. Also $8322 (Up on controller 2 draws tiles while `$3C` = 5) and $6CA1 (A + B + Up in a scene that is not known).

### Emulator notes (December 2026)

- To get into the house: start with side A, wait for the speech bubble that asks for side B, turn the disk. It takes about two minutes.
- Up x20, Down x20 on controller 2: `$7DC9` goes to 1 and the menu code raises it to 3; the icons change.
- A x15: `$8511` = 0F. A second rabbit stood on the left. Select x13, Right: the flower was in the frame, which is empty otherwise.
- In the first test of ! and ? another picture of the menu was chosen, so nothing happened.
- 8 noises 40 frames apart: `$D124` reached only 7 when it was read; nothing was seen.

Seen in MesenCE (31 December 2026): right after the code, Right six times and A: $81FD ran, `$855E` = 1. $8560 then opened and shut doors (25 and 20 times in about 660 frames) and $85D0 played 67 notes; without choosing ! neither ran. Right seven times and A: $7718 ran, `$D13D` = 1, and it stayed 1 while `$85` was not 0. $6545 is called only from $8942, when `$85` is 0 and `$27` is 0, $52 or $60. With `$85` = 0 and `$27` = $60 set by hand for 100 frames `$D13D` went from 2 to 6 in the time we watched; the girl and the pet walked side by side through the kitchen, up the stairs and into the living room. By the code it ends at 9.
