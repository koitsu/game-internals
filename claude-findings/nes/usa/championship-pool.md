# Championship Pool (U)

Championship Pool (USA).nes

- MD5: 1940380c94d4b25cc49500c49343026b
- SHA1: 944a64a45f545d9a900bdc24a435b024b341709b
- SHA256: 98edcb7d1e28edc5d98e370fae996c1331fb4ee30bfa6dea0e78630b8e9039eb

## Secrets

No secret button code was found. The game was only checked by a script, except for one part, and nothing was tried in the emulator.

- Holding **Select** with a direction (such as **Up**) leaves the table.
- The word CHEAT in the menus is an ordinary line.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $D73D, RESET $E3E7, IRQ $D880.

Status: **from code, not yet run.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $DFA6. Buttons in `$2D`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Leave the table

Combinations with Select leave the table ($BE2A). The words CHEAT and SECRET stand in the texts of the menus (bank 2 $863D "CHEAT", between TOURNAMENT GAMES and GAME LENGTH): this is an ordinary line of the menu. No button code was found for it.

### Other places with more than one button

- bank 2 $BD8F: `lda 2D; and #14; cmp #14; bne BD9A; jmp BE2A; and #10; beq BDE7; lda 058C` (Select + Up)

### Words in the program

These words were found as text: CHEAT, SECRET. They can be part of an ordinary menu; see above.
