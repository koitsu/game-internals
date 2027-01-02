# Sekiryuuou (J)

Sekiryuuou (Japan).nes

- MD5: bc45ab06d8b86298f75fc12e2cb26be0
- SHA1: 09af9bfd37b349da459f8ea5755d03a0a4bcd3b5
- SHA256: 4b344994df1dc2caa2f3bed622f627d71b1e20d66f1f7a0a1ea207709bcd336d

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $F1C4, RESET $FFF3, IRQ $FFF3.

Status: **read in the code; no secret found;** every use of the button variables that the tools find was read in the code; the rest of the game was not read line by line. Nothing was run.

The controllers are read at bank 7 `$C35F`: `$F5` new, `$F7` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The passwords

The game has exactly nine, of 16 signs each, at bank 6 $8F41. $8CEF compares what you typed with one after the other. Each of them is also in the text of the story (banks 1, 2 and 3), so the game tells you all nine. There is no special one. The number of the password, 0 to 8, chooses the chapter at bank 7 $C038.

### Other places

- Bank 6 $8092: Select changes the line on the title, $88D2: Start leaves the opening.
- Bank 7 $C3D8 to $C4C5: the cursor in the menus; A chooses, B goes back.
- Bank 7 $C993: a page that waits for Select.
- Bank 7 $DC5E: holding A makes the text faster.
