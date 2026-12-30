# Bubble Bobble (J) (disk)

Bubble Bobble (Japan).fds

- MD5: 7db302a54555c041d437b97665ad63cf
- SHA1: a28d16fdf8472ce311a0b5f0454b5da874ad86af
- SHA256: ffe10099c0075e330fee0f04709e9c9b1ad78526633d9587746b7083ededc63a

## Secrets

### Sound test

You need a controller on which all four directions can be pressed together, which a normal D-pad cannot do, and controller 2.

1. When the title picture is complete, press **Up + Down + Left + Right** on controller 1. A sound answers.
2. Hold buttons on controller 1 and press only **A** on **controller 2**. Each combination plays another sound.

Partly confirmed: the game accepted the four directions in the emulator. The rest comes from reading the code.

### Give a life away

With two players, press **Start** to pause, then **Select**. One of your lives goes to the other player.

Not tried yet: this comes from reading the game's code.

### SUPER game

After the ending the harder SUPER game is saved on the disk. On the title menu **A** switches it on and **B** off.

Not tried yet: this comes from reading the game's code.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$F5`/`$F6` new, `$F7` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Sound test: file 4 $60C7 `cmp #$0F`, `$610D` = 1; $6113 plays the number made by the held buttons (below $23).
- Life: file 6 $B0F5. SUPER: file 6 $B26A, `$046C`.

A text in file 7 near $7160 speaks of a secret door; what it needs was not worked out.

Seen in MesenCE: `$610D` = 1.
