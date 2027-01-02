# J.League Winning Goal (J)

J.League Winning Goal (Japan).nes

- MD5: edd1146e2bf768c531689af7068a2f21
- SHA1: 8dad51abb5a15fb2a64fd11af4d8a4f4c51ed0e4
- SHA256: 2ca40e4fdda6eaa5dad7c7082b8414600946ec1e98111ec847dc56f684f29872

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C103, RESET $FFD0, IRQ $C106.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: bank 7 $C666, into `$04` and `$05`. $C68E copies them: `$00` (controller 1) and `$02` (controller 2); A, B, Select and Start only when new, the directions as long as they are held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The game uses long addresses for its variables (`lda $0000` with three bytes), so the tools showed almost no uses. They were listed again with the long addresses and read.

Every use is ordinary: A, B or Start to go on (bank 1 $8698, bank 2 $A378, bank 5 $80EA and others), the menus (bank 1 $8F7C to $9AF1, bank 6 $8513 to $92C7), moving and kicking (bank 2 $8DCC and $8E42), Start for the pause (bank 4 $AD6C) and Select to end a display (bank 4 $BA9A). Reset ($C45A) looks at no buttons.
