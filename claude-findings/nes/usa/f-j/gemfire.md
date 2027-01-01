# Gemfire (U)

Gemfire (USA).nes

- MD5: 7a2d2a0cd2980bcca03cbf170375bdf9
- SHA1: 1f4d3e6edda3517bc836d9e275f1e725440a5587
- SHA256: b46a7b5fb2cac3b55b4d0e6b9617e27358a2412b1c99df37723d463dc1f72110

## Secrets

No secret code was found. The game has a hidden rule, and the list of commands has two buttons that the screen does not explain.

### Kind orders bring luck, harsh orders bring bad luck

The game keeps a hidden score for every region and never shows it. Each order that you give in a region counts:

- **+1**: giving food, and developing the land (cultivation or protection).
- **-1**: attacking, hiring soldiers, sabotage and plunder.
- **0**: moving troops, transport, searching, alliances and talks. They count as an order, but leave the score as it is.

After every third order in a region there is a chance of 40% that something happens there. Then the region starts again at zero. The score decides what it is:

| Score | What happens |
|---|---|
| +3 | some of the ruler's abilities go up by 3 to 8 (a unicorn, for example), or a Pastha joins you as a hired troop |
| +2 | 25 to 50 more food, gold or men |
| +1 | 2 to 7 more loyalty or cultivation |
| 0 | nothing |
| -1 | 2 to 7 less loyalty or cultivation |
| -2 | 25 to 50 less food or gold |
| -3 | 25 to 50 men fewer; or the banshee comes, and if the head of the family is in this region, one of the family's vassals dies |

So three kind orders in a row in the same region are the best way to luck.

While you have fewer than 20 regions, two other things can happen in this version: at +1 someone may sabotage the region (men, loyalty, cultivation or protection lose a fifth), and at -1 a neighbour may plunder it (a fifth of its gold and food goes to them).

Tried in the emulator by starting this part of the game with our own numbers, 12 times: the regions changed just as the program says. In normal play we saw the hidden score go up after giving food, but not yet an event.

### Advice and settings in the list of commands

- **Up** or **Down** in the list of the four kinds of commands: your adviser says what they think.
- **Select** in the same list: the menu with saving, speed and sound.

Not confirmed: this comes from reading the game's program. It was not tried in the emulator.

## Technical details

The script language of this game is explained in [koei/README-script.md](../../koei/README-script.md). `claude-findings/nes/koei/koei.py` decodes all its 573 routines.

Mapper 5, 16x16K PRG, 32x8K CHR. NMI $F60C, RESET $F500, IRQ $FE9C.

Status: **all button checks were read in the code, in the script language too; no secret code found.** Only the hidden score was tried in MesenCE.

Pad routine: the controllers are read at bank 15 $F9C1. Buttons in `$95`, `$96`, `$97`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The pad routine is at bank 15 $F9B4 (`$95`, `$96`). The scripts get the buttons with system function 17, only through $C580. `claude-findings/nes/koei/koeipad.py` lists the places, `claude-findings/nes/koei/koei.py` shows the scripts.

### Other region

The bytecode of the Japanese version, [Royal Blood](../../japan/p-t/royal-blood.md), has the same button checks. 422 of the 573 routines here are the same in both.

### The button checks

PRG offsets: $00201 Start skips the opening. $09401 is the list of commands: Up and Down set `$6D0E` = 1 and call $0AD4E, which shows the adviser ($0A2E6). Select answers 4, and $094F3 then opens the menu at $0CCA7. $0E971: B stops a long list, any other button shows the next page.
All others are menus with A, B and the directions, or wait for any button. No script reads `$95`-`$97` directly. The only routine that compares two texts ($3C26E) is never called.

### The hidden score

A region has 36 bytes from `$632D`. Byte 13 counts the orders, bytes 11-12 hold the score; PRG offset $088E5 changes both after an order. Once a month $06490 calls $05DBF for every region: if the count is 3, chance(40) decides, then $09969 (good) and $09C2D (bad) choose by the score, and both go back to 0. Tested with `claude-findings/nes/koei/koeidatatest.py events` in MesenCE (1 January 2027): 12 runs, all bytes as the code says; nothing changed at score 0 or after only two orders. [Royal Blood](../../japan/p-t/royal-blood.md) has the same rule, but not the sabotage and plunder for a player with fewer than 20 regions (`$67DB`).
