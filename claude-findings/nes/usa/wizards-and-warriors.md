# Wizards & Warriors (U): PRG0 and PRG1

Wizards & Warriors (USA).nes

- MD5: 382fe0f5657280f25cf287ca1c9fb166
- SHA1: f17202964de1ce41389da906a1a20fc8fa118f9d
- SHA256: ab79faab2477e7a938dc44ad1b309c3894c3bdf5e9cc2b007fce79543a1c84e2

Wizards & Warriors (USA) (Rev 1).nes

- MD5: 40a9d907f889478b21ea19171caf6317
- SHA1: 3ea0b59462f710d7188965e8e74c1907efdc370a
- SHA256: 22632f6132998bea8332530dbe32c7bb7d3fcb0de17e4af5001b526283f75329

## Secrets

No secret button code was found in either version. The parts of the game's code that check the buttons were read, but the game was not run to look for more. Hidden rooms and items were not looked at.

## Technical details

Mapper 7, 4 x 32K PRG. Status: **from code, not yet run.** Addresses are for PRG0.

Buttons: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.
`$16` = held, `$17` = newly pressed. Only pad 1 is read.

Two versions were read. The result below is the same for both.

### Version: PRG0

The older version. All addresses in this file are for it.

### Version: PRG1

Compared with PRG0 as 16K banks 0-7:

- Banks 0-5 are identical. They hold the pad routine and nearly all the button code.
- Banks 6 and 7 have small changes in level and room data. In bank 7, 8 data bytes were added at $D195, one branch near $D50C and two
  `sec` instructions near $D7A5 and $D7C5, so everything after $D195 there moved by 8-12 bytes.
- None of the changes touch `$16` or `$17`.

### Result: no joypad or Reset secret found, in either version

| Address | Use |
|---|---|
| $AAxx-$B1xx (first 32K bank) | walking, jumping, sword, climbing |
| $E6A1-$E77D | Up/Select use items; B throws the weapon |
| $829E, $B21C | Start pauses |
| $BF43, $BF93 | title: a button changes screen, Start begins |
| $C2EC-$C3B0 | high-score initials; none are treated specially |

Continue and intro screens can be skipped with any button.

**Reset:** the boot check for "ThE tAlE" at $0E-$15 only decides whether to keep the high
scores at $0100. There is no Reset counter.

### Not covered

Secrets that do not depend on buttons (hidden rooms, items). What the PRG1 changes fix in
the game was not investigated.
