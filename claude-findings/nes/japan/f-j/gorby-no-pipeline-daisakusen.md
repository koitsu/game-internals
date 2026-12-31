# Gorby no Pipeline Daisakusen (J)

Gorby no Pipeline Daisakusen (Japan).nes

- MD5: 3469b586bab30a009c9eafee4d8967ae
- SHA1: 99eb531812699f9f6043e6f2d7b084bea8baa784
- SHA256: 27911b94bb4960f8fe2f54d03b1782de3ec1cfb2db06cb91bf048d104dbdde47

## Secrets

The first two need your name in both lists of the RECORD TABLE after the same game: the list by score and the list by stage. The first records are 250000 points and stage 6, the second ones 200000 points and stage 5.

### Sound test

1. Take **first place in both lists**.
2. Enter the name **SDT**.
3. Under LEVEL SELECT move to **LEVEL 3** and press Start.

A screen SOUND TEST appears. The directions choose the number, A plays it, B stops the sound, Start leaves. Confirmed: tried in the emulator. (The places were set by hand; the name and the rest were typed with the controller.)

### Staff screen

1. Take **second place in both lists**.
2. Enter the name **STF**.
3. Under LEVEL SELECT press **Left exactly 29 times**, then Start. You have about 17 seconds.

The names of the makers appear. Confirmed: tried in the emulator. (Again with the places set by hand.)

### 64 times Left

Under LEVEL SELECT press **Left 64 to 67 times**, then Start without holding Select. This needs no record. The game plays a sound and remembers the code; this part was seen in the emulator. The straight upright pipe and the pieces from the same list then come every time instead of one time in four: in the emulator all 11 pieces of a game came from this list, and none of the first 9 without the code.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $9246, RESET $8000, IRQ $9246.

Status: **read in the code; tried in MesenCE.**

Pad routine: the controllers are read at bank 0 $99D3. Buttons in `$18`, `$11`, `$1A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- `$055D` and `$055E` are the number of old records that were beaten in the two lists (5 = first place, 4 = second), found at $A4E6 and $A54A. $A8E1 is the name entry: `$0580`-`$0582` are the letters, turned into tiles with bank 1:$C9E7 (A = 20, B = 22 ... Z = 52) and stored in `$055F` and after.
- $AA4B is the level select: `$0583` counts how often `$18` (pressed) is exactly 02 (Left); `$057D` is the level (0, 2, 4, 6). It ends with A, B or Start, or when `$057E` / `$057F` run out.
- $AAD3: `$055D` = `$055E` = 5, name 44 26 46 (SDT) and `$057D` = 2: $A627, the sound test (`$0583` from 1 to 17 hex).
- $AB0D: `$0583` AND FC = 40 and `$1A` (held) not exactly 20 (Select): `$0586` = 1. $85B5 then always takes the way to the table $8667 for the next piece; without the code only when `$50` AND 18 = 18, one time in four.
- $AB24: `$055D` = `$055E` = 4, name 44 46 2A (STF) and `$0583` = 1D (29): $A707, the staff screen.

### Seen in MesenCE

`$055D` and `$055E` were written at $A8C8, everything else was typed. SDT: `$056B`-`$056D` = 44 26 46, the sound test opened and the number changed. STF: `$0568`-`$056A` = 44 46 2A, `$0583` = 1D, the staff screen opened. 64 times Left: `$0583` = 40, `$0586` = 01.

Seen in MesenCE (30 December 2026): 64 times Left: $85B5 ran 11 times and $85C4 (list $8667) 11 times. Without the code: 9 and 0 times. The list has only the values 20, 22 and 24; 20 is the most frequent. 71 presses did not set `$0586`.
