# Nobunaga's Ambition 2 (U)

Nobunaga's Ambition II (USA).nes

- MD5: f9bdb850c28d5e8249331cbafc7c4212
- SHA1: 3164269421337a28b7713aa33fe31f8664948e24
- SHA256: 1497c5f4524964d2a068ce71718b89bc181b0ffc6e05aa8c9187c6b08eef6651

## Secrets

### Music test

1. Let the opening run without pressing anything, until the daimyo are introduced one after the other.
2. Press **Select**. PUSH START BUTTON appears.
3. Press **B** and hold it for a moment. "MUSIC NO =" and a number appear.
4. **A** goes to the next piece (0 to 15), **B** to the one before. **Start** goes on to the game.

In step 3 **A** shows the introduction of the daimyo again.

Confirmed: tried in the emulator.

## Technical details

The script language of this game is explained in [koei/README-script.md](../../koei/README-script.md). `claude-findings/nes/koei/koei.py` decodes all its 866 routines.

Mapper 5, 16x16K PRG, 16x8K CHR. NMI $F641, RESET $F500, IRQ $FF34.

Status: **from code; the music test was run in MesenCE.**

Pad routine: $F986, called in the NMI. `$6E` / `$6F` controllers 1 and 2 held.
A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: music test

1. Let the opening run without pressing anything, until the daimyo are introduced one after the other.
2. Press **Select** (Select + B also works). The introduction stops and "PUSH START BUTTON" appears.
3. Press **B**. "MUSIC NO =" appears with a number.

| Button | Effect |
|---|---|
| A | next piece, 0 to 15 |
| B | previous piece |
| Start | leave, and go on to the game |

Hold B for about a third of a second; a very short press can be missed.

Seen in MesenCE: "MUSIC NO = 0" appears, A and B change the number, and Start leads to the choice New game / Saved game.

At step 3, **A** shows the introduction of the daimyo again instead, and **Start** goes on to the game.

How it works: the opening is the bytecode function at bank 8 $92AA. During the introduction $8EFE looks for Start and Select. Start ends the opening; Select makes $90A8 return 1, and only then does the function
reach the part at $95AD that knows A and B. Nothing on the screen mentions either button.

### Other checks

The game logic is Koei bytecode. `claude-findings/nes/koei/koei.py` recognised every instruction in all 866 functions. Programs get the pads with system call 15, through $C5D0, $C5FA and $C898 in bank 15. All callers were checked:

| Code | Buttons handled |
|---|---|
| bank 8 $8ED5, $9259, $94A0 | Start, to skip the opening |
| bank 0 $9048, $A6C0; bank 2 $A907; bank 4 $8AB5; bank 15 $C9A8, $CBA9 | menus and map: directions, A, B |
| bank 15 $CCEA | Left or Right, for yes and no |
| the rest | A, B or any button |

Outside the opening Select and Start are never named.

### Other region

The Japanese version, [Nobunaga no Yabou - Sengoku Gunyuuden](../../japan/k-o/nobunaga-no-yabou-sengoku-gunyuuden.md), has the same music test (bank 8 `$920C`; seen in MesenCE).

### Reset

No button is read there.
