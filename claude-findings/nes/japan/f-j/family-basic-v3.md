# Family BASIC V3 (J)

Family BASIC V3 (Japan).nes

- MD5: 0cc06af39cb084885c34233b1b93b975
- SHA1: 04a2ad94ff02aab2135557c70900071eff41be82
- SHA256: 3ef89038057ad63bb6ab31e0e764d8d30062a4565b3ad8269680e064786e22bd

## Secrets

### Draw the heart with your voice (GAME 0)

1. Type **GAME 0** and press RETURN. After a tune it asks PLAY ? Y/N=>. Type **Y** and press RETURN.
2. The screen goes black and nothing happens. No button helps. Make a noise into the **microphone of controller 2**.
3. As long as there is noise, the computer draws a big heart, dot by dot, and then fills it. When it is quiet, it stops.
4. Go on, and two small figures walk towards each other. When they meet, the screen says PERFECT and plays a tune.

The number behind SCORE counts the steps. With **N** instead of Y the computer shows all this by itself.

Confirmed: tried in the emulator from the start to PERFECT. Without noise, and with the buttons of both controllers, the screen stayed black. The game does not tell you about the microphone; the manual may do so, we do not have it.

### Another name for STAR KILLER (GAME 3)

1. Type **GAME 3** and press RETURN. The title is STAR KILLER. Answer the question with **N**.
2. Stop the game with the **STOP** key, type **CLS** and then **LIST 10,70**.

The first line of the program is a remark of its makers: "AREA 88 V7.3", so the game once had another name.

Confirmed: seen in the emulator.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $00ED, RESET $80BA, IRQ $80BA.

Status: **the start, the list of commands and the four built-in games were read in the code; the two finds were tried in MesenCE.** The commands themselves (how each one works) were not read line by line.

Pad routine: the controllers are read at bank 0 $884F, bank 0 $B971. Buttons in `$0634`, `$63`, `$24`, `$6F`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Bit 1 of $4016, which looks like a hidden input, is the cassette recorder.

### Start and commands

- There is no start program with questions here, unlike [Family BASIC](family-basic.md): no name, no greetings, no fortune teller. RESET $80BA checks the keyboard and the backup switch, and shows a message if one of them is wrong. $4C at $6001, written by the BACKUP and SYSTEM commands ($8198), or `$9E` = $59, written at the first start ($8183), keep the program in memory; BASIC HOT START is the message for it.
- The words of the language are at bank 1 $CCAB to $CEBD, the addresses of their code from $CEBF. Every command in the table of addresses has a word in the list that LIST prints, so there is no command without a name. SYSTEM and BACKUP are the same command ($818F). The rarer words are CAN, CUT, ERA, TR, FIND, FILTER, CLICK, VCT and CRASH. We do not know which of them the manual explains.
- GAME ($AD5B): 0 to 3, all other numbers are an error. With ",1" the background of the game is loaded too. GAME 2 without it has no floor, and the game is over at once.

### The built-in games

The games are normal BASIC programs at bank 1 $D400 (GAME 0), $DBFE, $E682 and $F308 (GAME 3).

- GAME 0, line 60: Q=PEEK(&H4016) AND &H4, and with N Q=999. Lines 230, 330 and 440 wait while the same PEEK gives Q. Bit 2 of $4016 is the microphone of controller 2. 999 never fits, so with N the game never waits.
- GAME 1 offers its own editor openly (カイゾウスル? B=スル). GAME 2 has no odd button tests. GAME 3, line 1150: the answer N sets M=1, the computer as player 2.

Seen in MesenCE (31 December 2026). The emulator has no keyboard in our test scripts. So the text was put in the place from which the program itself types the function keys ($0480, `$67` = 0, `$66` = $FF; `tools/famibasic_v3_type.ps1`). GAME 0 with Y and 4 x 110 short noises: heart, PERFECT at score 396. Y without noise; Y with A, B, Start, Select, Up, Right and A, B of controller 2: black screen. N: PERFECT at score 449 by itself. GAME 3, N, stopped, LIST 10,70: line 10 '"AREA 88 V7.3". For the STOP key the result of its test ($8852) was changed for a moment.
