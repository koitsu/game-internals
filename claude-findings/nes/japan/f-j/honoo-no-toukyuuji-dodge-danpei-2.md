# Honoo no Toukyuuji - Dodge Danpei 2 (J)

Honoo no Toukyuuji - Dodge Danpei 2 (Japan).nes

- MD5: 56ab159c03869ae06f1439497d97092c
- SHA1: c8132a722875937dd7c49ccf76ec4c2eb9a123bf
- SHA256: 8bad67c4a77703f2b00d41eeece1457c5249a23e3090ceba2682a2721d67ad7d

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 69, 16x16K PRG, 32x8K CHR. NMI $F645, RESET $F536, IRQ $F816.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: bank 15 $FD3E; other banks hold copies of it. Controller 1: `$F7` held, `$F5` new. Controller 2: `$F8` and `$F6`, without Select and Start.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Every use is ordinary: Start or A on the title and to end the demo (bank 15 $F4EA, bank 11 $A447), Up and Down in the menus (bank 10 $926C to $9520), yes or no before a saved game is deleted (bank 10 $9591), choosing the players (bank 10 $96A8 and $9868, both controllers), Up in the match (bank 0 $8990, bank 10 $8C32; what it opens was not looked up), and moving, throwing and catching (bank 0 $963F, for player 2 $84EE). Controller 2 works only in the game for two.

There is no password, so the word HEBE of the [first game](honoo-no-toukyuuji-dodge-danpei.md) cannot be used. Reset looks at no buttons.
