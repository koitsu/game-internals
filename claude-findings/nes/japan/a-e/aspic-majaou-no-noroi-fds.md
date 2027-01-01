# Aspic - Majaou no Noroi (J) (disk)

Aspic - Majaou no Noroi (Japan).fds

- MD5: 5c0dd32b9a73593cd1cfb18d74e5ca5f
- SHA1: 2d1a8a1ea95f015e3dea37ce3ab6105d38eb64f6
- SHA256: 39b50df59a820fac359d6e59f52fbf1d20b4a6ec74557b9594b1374680851db5

## Secrets

### Watch the ending at once

1. Start a game from the title menu, up to the message that asks you to turn the disk to the other side.
2. Hold **A + B + Select + Start** on controller 1 just before this message appears and keep holding.
3. Within about 4 seconds make a noise in the **microphone** of controller 2.
4. The game loads another part of the disk: the ending.

Confirmed: tried in the emulator. The noise was given to the game as a signal on the controller port, not with a real microphone.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the controllers are read at file 16 $88E3, file 17 $D79B. Buttons in `$34`, `$35`, `$11`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Microphone combination

Hold **A + B + Select + Start** and make a noise in the microphone of controller 2: the program goes to $D720. What happens there was not proved; it looks like saving or ending the game. (Solved below: it loads the ending.)

### Other places with more than one button

- file 33 $A3D1: `lda 34; cmp #48; beq A390; cmp #08; beq A3FB; cmp #01; beq A41D; cmp #02` (B + Up)

### Read again in the code (26 December 2026)

It neither saves nor quits. File 16 $88DA reads the pads once (`$34` must be exactly $F0). Then it sets `$A0` = $FF and waits up to 255 frames for a change of the microphone (`$4016` & 4). On a change it writes `$D723` = $0F, `$D724` = 0 and jumps to $D720, the program loader ($DB58).

- $D723 is the number of a program. The table at $DC79 gives its list of disk files; number $0F has files with the IDs $50 and $02: file 14 at $8000 (code), file 9 at $6000 (graphics), file 3 at $A000.
- The game itself loads number $0F at file 33 $81F2, when `$062F` = 1 and a certain event ends the last part. File 14 is a film with moving pictures and its own music, and it ends in an endless loop ($81D6). So it is the ending.
- $88DA is called only at file 16 $82F9: after message $0D and before $9218, which waits until the disk is taken out (`$4032` bit 0). So this is the message for the change of the disk side after the title menu.

To test: `$34` = $F0 at $88DD, then the microphone bit changes: `$D723` = $0F. The files with ID $50 are on side A, so do not turn the disk.

Seen in MesenCE (26 December 2026): START chosen, the four buttons held until PLEASE SET B SIDE: `$34` = $F0. The microphone was imitated by writing 1 to `$11`, the value it is compared with: `$D723` = $0F and a film with figures and text began.

Seen in MesenCE (26 December 2026): again with the microphone signal where the hardware gives it, bit 2 of port $4016, for 8 frames while A + B + Select + Start were held: `$D723` = $0F, and the ending began with its text. The same without the signal: `$D723` = 1 and PLEASE SET B SIDE stayed.

Read again on 31 December 2026: the other places with `$34` are the menus, the towns, the fights and walking, each for one button. The microphone is read only at file 16 $88E3.
