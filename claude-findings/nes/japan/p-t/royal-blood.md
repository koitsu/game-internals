# Royal Blood (J)

Royal Blood (Japan).nes

- MD5: 864fdd02b4958ced1fc1a8540c238c64
- SHA1: f3e264ec64a5160ebcca7dea346bc63a853153d0
- SHA256: 0ae0a1a14e1784a3bcc82dbc297bc297dd14e577e072d0fb0a2df2bd4e82cd1d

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

Tried in the emulator by starting this part of the game with our own numbers, 12 times: the regions changed just as the program says. It was not seen in normal play.

### Advice and settings in the list of commands

- **Up** or **Down** in the list of the four kinds of commands: your adviser says what they think.
- **Select** in the same list: the menu with saving, speed and sound.

Not confirmed: this comes from reading the game's program. It was not tried in the emulator.

## Technical details

The script language of this game is explained in [koei/README-script.md](../../koei/README-script.md). `claude-findings/nes/koei/koei.py` decodes all its 570 routines.

Mapper 5, 16x16K PRG, 32x8K CHR. NMI $F60C, RESET $F500, IRQ $FE9C.

Status: **all button checks were read in the code, in the script language too; no secret code found.** Only the hidden score was tried in MesenCE.

Buttons: `$95` / `$96`; pad routine bank 15 `$F9C1`, system call 17 (through `$E8EE`), used by `$C580`. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The game is Koei bytecode. It was taken apart with `claude-findings/nes/koei/koei.py`, and every call that reads the pad was read. Every instruction in its 570 functions was recognised. Start skips the pages of the opening (bank 0 `$8201`); the rest are menus with the directions, A and B.

### Up, Down and Select in the list of commands

PRG offset $093B1: Up and Down set `$6D0E` = 1 and call bank $E5, the adviser. Select answers 4, and $0948B then opens the menu of bank $E6. It is the same as in the American version, [Gemfire](../../usa/f-j/gemfire.md).

### The hidden score

A region has 36 bytes from `$632D`. Byte 13 counts the orders, bytes 11-12 hold the score; PRG offset $088F7 changes both after an order. Once a month $05D7C calls $05CE0 for every region: if the count is 3, chance(40) decides, then $099D2 (good) and $09BAC (bad) choose by the score, and both go back to 0. Tested with `claude-findings/nes/koei/koeidatatest.py events` in MesenCE (1 January 2027): 12 runs, all bytes as the code says; nothing changed at score 0 or after only two orders. [Gemfire](../../usa/f-j/gemfire.md) has the same rule; there a player with fewer than 20 regions can also meet sabotage and plunder.
