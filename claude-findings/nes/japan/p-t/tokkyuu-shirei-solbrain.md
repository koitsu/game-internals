# Tokkyuu Shirei - Solbrain (J)

Tokkyuu Shirei Solbrain (Japan).nes

- MD5: 236f1d3246b35b8bfaefa1b98f366ab0
- SHA1: db5170c1051fca111a98980bc3342883f95cc848
- SHA256: 21728c46646e497219b9607b50cb30b5e1ca04b64d9684c86274b08355b7cb0f

## Secrets

### Test mode: music, sounds and six bosses

1. On the title screen press **A, A, A, A, B, B, B, B, A, B, A, B, A, B, A, B**.
2. TEST MODE opens. **Select** moves down, **Start** chooses:
   - BGM TEST and SOUND TEST: **A** and **B** change the number, **Select** plays it, **Start** goes back.
   - BOSS A to F: the game starts at that boss.
   - EXIT.

Confirmed: tried in the emulator. BOSS A was started; the other five were not.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FACF, RESET $F8F8, IRQ $C2E0.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $C8AC.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

This is the Japanese version of Shatterhand.

### Secret: test mode

**On the title press A, A, A, A, B, B, B, B, A, B, A, B, A, B, A, B** ($D226, list at $D252). TEST MODE opens (state $24). It is the same
as in the [American version](../../usa/p-t/shatterhand.md): a music test, a sound effect test, and a direct start at one of six bosses.

**Select** moves the pointer through the nine lines and **Start** chooses ($D79F-$D81E):

| Line | What it does |
|---|---|
| Music test | numbers 0-16 |
| Sound test | numbers 0-64 |
| Six bosses | starts the game at that boss ($D92B) |
| Exit | leaves the menu |

In the two tests A and B change the number, Select plays it and Start goes back ($D880-$D92A).

Seen in MesenCE (26 December 2026): TEST MODE opens with BGM TEST, SOUND TEST, BOSS A to F and EXIT. Select and Start open the sound test. The bosses were not started.

### Read again: the six bosses

The nine lines jump through the table at $D816: states $2A, $33, $48, $30, $41, $42, $4A, $4B and $04. The boss lines put a number for the place into `$55` ($D92B: 8, the next one $0C) and go on with state `$02` = $1D.

To test: Select twice (line BOSS A), Start: `$4C` = 2, `$02` = $1D and the fight begins.

Seen in MesenCE (26 December 2026): Select twice, Start on the line BOSS A: READY, then a fight against a boss with a tail in a blue hall.
