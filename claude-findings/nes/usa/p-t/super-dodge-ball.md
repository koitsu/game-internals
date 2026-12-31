# Super Dodge Ball (U)

Super Dodge Ball (USA).nes

- MD5: f8b41a9c3444061b148fe948685b7138
- SHA1: 75dad8b461864ddd396c75bdb68378bb2bc47d99
- SHA256: 36fe18ef11f9dc7ac1dc563f4b4a6af84fb48a04660f2cabe7885dc24983fa3a

## Secrets

No secret button code that works on the NES was found.

Two things are left over:

- On some menu screens the players react to noise in the microphone of the Japanese Famicom. NES controllers have no microphone. It is only decoration.
- Test buttons of the developers on controller 2 are still in the game, but they do nothing.

## Technical details

Mapper 1, PRG 8 x 16K (bank 7 fixed at $C000), CHR 16 x 8K.

Status: **from code; the microphone reactions (leftover 1) were run in MesenCE, the debug keys (leftover 2) were not.**

**Result: no joypad or Reset secret that works with standard NES controllers.**
Two leftovers were found: Famicom microphone reactions, and debug keys that nothing calls.

Pad routines $FDC2 (menus) and $D9E8 (match). Newly pressed `$F5`/`$F6`, held `$F7`/`$F8`;
match code collects presses in `$0304,x`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Leftover 1: microphone reactions

**What it does: the players shown on two menu screens react when you make a noise into the Famicom's microphone. It is only decoration and changes nothing in the game.**

The game reads bit 2 of `$4016`, which is the microphone on a Famicom's second controller. Standard NES pads never set it.

| Screen | Without noise | With noise |
|---|---|---|
| GAME MODE, animation 0 or 1: a player walks in and stands still ($B4E2) | he stands there, then walks off | he turns his head and looks at you, stays a little longer, then walks off |
| GAME MODE, animation 2: nobody appears for about 2 seconds ($B524) | nothing happens | a player falls from the top of the screen with his arms up, at a random place. Noise again during the fall ($B55B) ends it early. |
| BEAN BALL, 1 PLAYER / 2 PLAYERS ($B777) | a player with his back to you swings his arms | he stops, turns round and looks at you for a moment, then goes on |

One of the three GAME MODE animations is picked at random (`$1B`; $F43C -> $FBB5 -> bank 3 $B371). The BEAN BALL one is bank 4 $9252 -> $FBC6 -> bank 3 $B712.

Seen in MesenCE: all of the above except the second noise during the fall, each compared with a run without noise. The noise was made by a script that sets bit 2 when the game
reads `$4016`, and the script also chose which GAME MODE animation played.

### Leftover 2: unused debug keys (pad 2, one-player mode)

No `JSR`, `JMP` or address table points to either routine, so no input reaches them.

- $FBF9: pad 2 A sets the match-end flags (`$78 |= $81`). Pad 2 B zeroes `$80`,
  or `$81` if pad 2 Down is held (the two sides' player counts).
- $FC20: pad 2 Up sets the match number `$71` to 7 and zeroes `$80`, ending the current match on the last one.

### Consumers checked

| Code | Use |
|---|---|
| $EFB4 | Start leaves the intro |
| $F430-$F530 | Mode and difficulty menu: D-pad, Select, Start |
| $F63A | Pause (Start) |
| $F267, bank 1 $BA6D | Wait for a button |
| bank 4 $8F2F, $8F70, $925B, $9413, $9735, $99A0, $9ED1, $9F1E | Team, player and stats screens |
| bank 7 $CEDE, $D5DA, $D8F3 | Match control and skipping the end of a match |

No sequence table, held combination or button counter in any of them.

The hidden final match is decided by play, not input: $CEC9/$C1BA check match 7 and `$81` = 3.

### Reset

$FFA4 tests `$0102/$0103` for `35 53`, but both paths go to the same start-up code at $F036, and no
instruction storing to `$0102` was found. No Reset counter.
