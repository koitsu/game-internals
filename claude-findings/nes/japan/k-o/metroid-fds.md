# Metroid (J) (disk)

Metroid (Japan) (Rev 1).fds

- MD5: 867ea5239cd206c5e2cd8b4f131a965b
- SHA1: 6c0f92d3fb532d689fdbb72472b1470afb54383f
- SHA256: 1d850fc5118bf39d8f955a65d563660fc7dda47efc572e8e4b5a14cf65828d86

Metroid (Japan) (Rev 2).fds

- MD5: d68f36d25a3474663bb1decfe0fcb395
- SHA1: d902169f4db2a5127d808cca8539c3ca924f4039
- SHA256: 4b15046778db8a62edac62578d807b2506200e03f07a90b09a207534112d0890

Metroid (Japan) (Rev 3).fds

- MD5: 2338b3a06f0d5028c594ea74d4b2c7ad
- SHA1: 147161cf4acbe9fa9e24867bd482dfc0a0abfe66
- SHA256: b5fe3ad72c415d8186dc3d5121685fdd1ee16c5ea6268d75a739aa608e2765ae

## Secrets

### Save and stop without dying

1. Press **Start** on controller 1 to pause.
2. Hold **A + Up on controller 2**.

The screen for "continue or save" comes, the one you normally only see after you lost all your energy. **Select** chooses, **Start** confirms.

It does not work after Mother Brain is beaten or while the escape time runs.

Confirmed: tried in the emulator.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **read in the code; confirmed in MesenCE (Rev 3).** All places that look at the buttons were read.

Pad routine: the controllers are read at file 0 $D017, file 1 $6951. `$12` / `$13` = new buttons, `$14` / `$15` = held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### End the game with controller 2

Hold **A + Up on controller 2** during the pause: the game stops and goes on to the screen where you save, without having to lose all your energy (file 6 $6E15).

### Other places with more than one button

- file 1 $870D: `lda 15; cmp 873B,x; beq 8722; ldy 873C,x; bne 872A; dex; dex; dec 57`
- file 6 $6E15: `lda 15; and #88; eor #88; bne 6E2D; lda 98; cmp #03; bcs 6E2D; ldy 010B` (Start + Right)

### Version: Rev 2

Famicom Disk System image, 2 sides. No mapper.

The scan gives the same result as for the first ROM.

### Version: Rev 3

Famicom Disk System image, 2 sides. No mapper.

The scan gives the same result as for the first ROM.


The addresses above the version sections are those of `Metroid (Japan) (Rev 1).fds`.

### Read again: button bits and conditions

The buttons of `$15` are A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01. The note "(Start + Right)" above is wrong: $88 is A + Up. The three versions have the same code.

File 6 $6E15 runs only during the pause (`$1E` = 5). It needs `$98` below 3 and `$010B` = $FF. Then `$1E` = 6 ($6E2E), the screen that also comes after death: continue gives `$1E` = 1, saving gives `$1E` = 7.

To test: in play Start, then controller 2 A + Up: `$1E` = 6.

Seen in MesenCE (26 December 2026): Rev 3: in play Start, then A + Up on controller 2: `$1E` = 6 and the screen CONTINUE / SAVE came. Rev 1 and Rev 2 were not tried with the code.

Read again on 31 December 2026: the other places with these variables are moving, shooting, the pause and the menus. File 1 $8707-$8738 (`$57`, `$58`) writes down the held buttons and how long they are held, like a recorder for a demo. No other code was found.
