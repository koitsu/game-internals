# Genghis Khan (U)

Genghis Khan (USA).nes

- MD5: 0711b5d57ce9288723821bbc00d9786f
- SHA1: be6df10faf0769db322ead20d284d263798a70db
- SHA256: 2084e5d36ae363a471057a2a411fb97a8d3e1c1d5ad4db6d2940fb948986d9b2

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

The script language of this game is explained in [koei/README-script.md](../../koei/README-script.md). `claude-findings/nes/koei/koei.py` decodes all its 986 routines.

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C0D9, RESET $C000, IRQ $C14B.

Status: **from code, not yet run.**

### Result: no secret codes found

The game logic is Koei bytecode, run by an interpreter in bank 15 (function entry $EF85). It is the same interpreter
as in Bandit Kings of Ancient China, at other addresses; `claude-findings/nes/koei/koei.py` finds it by itself and recognised every
instruction in all 986 functions it found.

The NMI reads both pads into `$6E`/`$6F` (held): A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.
Programs get them with system call 6 ($C492), and every use of that call was checked:

| Code | Buttons handled |
|---|---|
| Bank 0 $A622, $A630 | Opening: Start on controller 1 skips |
| Bank 0 $8B76, $A058; bank 15 $D1FD, $D462, $D5C6 | Lists, menus and numbers: A, B and directions |
| Bank 0 $A02F, $A11F | A only, or any button |
| Bank 5 $91C6 | Map cursor: A, B and directions |
| Bank 15 $CB28, $CC59, bank 4 $95B2, bank 5 $B651 | Any button |

`switch` compares the whole pad byte, so a combination of buttons matches nothing. Select is never named, and nothing
stores or compares a sequence.

### Reset

RESET starts over. No button check, no Reset counter.
