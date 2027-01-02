# Kaiketsu Yancha Maru (J)

Kaiketsu Yancha Maru (Japan).nes

- MD5: 09edc00a5cca82c029984efeeda95896
- SHA1: 06fa9e97fa1c7bccea072d7b442cc40a2acc28ca
- SHA256: a15fb4bc491f65b4ea23cdedde3c93a6192c5e0db548e7d547cbab353c805b61

## Secrets

### Hidden places

Rounds 1 to 7 have hidden places. Most of them are **shortcuts**: you go through a small room and come out several screens further on.

Screens are counted from 1, as at the bottom of the screen ("ROUND 1-9"). X and Y are the spot on that screen, counted from the top left corner, from 0 to 255. Touch the spot and do what the table says.

| Round-screen | X, Y | What you do there | You come out at |
|---|---|---|---|
| 1-9 | 24, 128 | **B** facing left, then **B** facing right | 1-11 |
| 1-10 | 136, 160 | **Down**, then **A**, then **B** facing right, then **B** facing left | 1-10 |
| 2-6 | 80, 24 | only touch it; it is high up | 2-9 |
| 2-10 | 128, 80 | in the air: **B** facing left, then **B** facing right | 2-11 |
| 3-8 | 16, 96 | press **A** four times | 3-10 |
| 3-4 | 192, 144 | touch five spots in turn: this one, (176, 80), (208, 144), (176, 80), (208, 144) | 3-4 |
| 4-1 | 40, 80 | hold **Down** for 3.5 seconds | 4-8 |
| 4-11 | 56, 128 | press **A** three times, then touch (112, 168), where something appears | 4-12 |
| 5-5 | 216, 136 | hold **Down** for 2 seconds | 5-5 |
| 5-8 | 80, 144 | hold **Down** for 1.6 seconds, then make a noise in the **microphone** of controller 2 | 5-12 |
| 6-4 | 128, 184 | only touch it | 6-7 |
| 6-9 | 184, 128 | touch eight spots in turn: this one, then (224, 72) and (184, 120) by turns | 6-9 |
| 7-3 | 96, 136 | hold **Down** for 2 seconds | 7-6 |
| 7-4 | 0, 136 | hold **Down** for 2 seconds | 7-6 |
| 7-4 | 160, 136 | hold **Down** for 2 seconds | 7-6 |
| 7-5 | 64, 136 | hold **Down** for 2 seconds | 7-6 |
| 7-5 | 224, 136 | hold **Down** for 2 seconds | 7-6 |

Confirmed: tried in the emulator for 1-9, 2-6, 3-8, 4-1, 5-5, 5-8, 6-4 and one place in round 7. The spots were moved to the hero for that, so their positions come from the code. For 5-8 the noise was imitated; without it the place stayed closed. The other places come from the code only.

## Technical details

Mapper 97, 16x16K PRG, no CHR ROM. NMI $8020, RESET $8026, IRQ $8026.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 15 $90C6 (runs at this address; the lists call it $D0C6), read until two results are the same. Held buttons in `$57` (controller 1) and `$59` (controller 2). The game itself uses `$5B` and, for the last ones, `$5C`. Bank 8 $ABE9 reads bit 2 of $4016 directly: that is the microphone.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The hidden places

The American version, [Kid Niki](../../usa/k-o/kid-niki-radical-ninja.md), has the same places; its write-up describes the rooms. The two ROMs were compared:

- The list of the spots (111 bytes: kind, height, position, screen) is the same byte for byte: here at bank 1 $AF88, there at bank 1 $B245.
- The code for opening the places is at bank 8 $A919 to $AC8E here (it runs at $E919 and up). Apart from moved addresses it is the same as in the American version.
- The screens where you come out are the same numbers in the same order (at $0088, $00C3 and $00FE from the start of each bank, banks 0 to 6 here and 2 to 8 there).

Each place can be opened once; the bits are in `$05E0` to `$05E2`, and the number of the place goes to `$0599`.

Place 5-8 is at bank 8 $ABCF: `$040F,x` counts 96 frames with Down held, then bit 2 of $4016 must change from 0 to 1 (`$040E,x` keeps the last value).

Seen in MesenCE (1 January 2027): the round was set by hand (`$D1` and `$D3`), the spot was moved to the hero, and the enemies were switched off. Then only buttons:

| Place | Result | Comes out at (`$03D6` + 1) |
|---|---|---|
| 1-9 | `$05E0` = $01, skeleton cave | 1-11 |
| 2-6 | `$05E0` = $04, at once | 2-9 |
| 3-8 | room opened after the presses of A; five presses in a row opened it, four did not; the first one probably came while the hero was still falling | 3-10 |
| 4-1 | `$05E0` = $40 | 4-8 |
| 5-5 | `$05E1` = $01, candle room | 5-5 |
| 5-8 | `$05E1` = $02, hall with golden Buddhas | 5-12 |
| 6-4 | `$05E1` = $04 | 6-7 |
| round 7, first spot | `$05E2` = $10 | 7-6 |

Controls: 5-5 without Down, 5-8 with Down but without the noise, 4-1 with Down for only 150 frames, and 3-8 with fewer presses stayed closed.

The other uses of the buttons are ordinary: Select and Start on the title (bank 14 $8CE5), Start for the pause (bank 15 $DC7F), and Select for the thing in use (bank 15 $C7E0). Reset looks at no buttons.
