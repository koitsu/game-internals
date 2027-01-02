# Shougi Meikan '92 (J)

Shougi Meikan '92 (Japan).nes

- MD5: b4abfbaa6c145fefe9350f131279c016
- SHA1: 52ddddea64a9d27214ccaafda330075a97244074
- SHA256: 7f9bdeeffb4dd176390bb84fb353e3ac041987d6224a66825a9201307bcc2217

## Secrets

### Switch the music off (controller 2)

Press **A or B on controller 2** at any time. The music stops. Press again and it comes back.

Confirmed: tried in the emulator in Shougi Meikan '93; the code here is the same.

### Move the picture (controller 2)

Choose a game, and wait at the board where the game asks you to start with A or go back with B. Hold a direction on **controller 2**. The picture moves by up to 5 dots, perhaps for televisions that cut off the edge.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 16x16K PRG, no CHR ROM. NMI $A100, RESET $E100, IRQ $A21D.

Status: **read in the code and tried in MesenCE;** every use of the button variables that the tools find was read in the code; the rest of the game was not read line by line.

Pad routine: the controllers are read at bank 14 $A4A2. New buttons in `$17` (controller 1) and `$18` (controller 2), held ones in `$19` and `$1A`. `$00` and `$01` are the controllers in the expansion port, which are added.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Controller 2

- $E20F, which runs in each frame, calls bank 15 $C119. A or B, new on controller 2, puts the number of the music `$0600` into `$FA` and plays number 5, which is silence. The next press puts it back.
- Bank 15 $F29E (waiting at the board) calls $C13E: the held directions of controller 2 change `$F4` and `$F6`, which move the picture.

Controller 2 is tested nowhere else. In [Shougi Meikan '93](shougi-meikan-93.md) the same two things are there, and more.

Seen in MesenCE (1 January 2027): `$F4` and `$F6` went from 0 to between -5 and 4, and the board moved on the screen. The hidden credits of '93 are not in this game: holding A + B with Start on the title gave the normal menu, and the code for it is missing.
