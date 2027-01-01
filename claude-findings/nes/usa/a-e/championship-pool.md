# Championship Pool (U)

Championship Pool (USA).nes

- MD5: 1940380c94d4b25cc49500c49343026b
- SHA1: 944a64a45f545d9a900bdc24a435b024b341709b
- SHA256: 98edcb7d1e28edc5d98e370fae996c1331fb4ee30bfa6dea0e78630b8e9039eb

## Secrets

### Straight to the world championship (SECRET WARP)

1. Choose the **Challenge** and in it **Speed Pool**.
2. Finish the **first** game (round 1 of 3) with a score of **140 or less**.
3. Do not press Reset or switch off. Start the **Tournament**.

You begin in the BCA World Championship, the last tournament, and not in the regional qualifying. The game itself explains this on a page SECRET WARP, but only when you have reached the World Championship.

Confirmed in two parts: tried in the emulator. The balls were taken off the table by hand; a score of 140 opened the warp, and 141 did not. With the warp set by hand, the Tournament began with the World Championship, and without it with the regional qualifying. Both parts were not played in one go.

### The perfect interview

Win the World Championship. A reporter, Joe Nozerack, asks three questions. Choose the **third answer** each time, and he says goodbye with another text: you answered all the questions correctly.

Not tried yet: this comes from reading the game's code.

### Not secrets

- Holding **Select** with a direction (such as **Up**) leaves the table.
- The word CHEAT in the menus is an ordinary line.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $D73D, RESET $E3E7, IRQ $D880.

Status: **read in the code; the warp was confirmed in MesenCE in two parts, the interview is from the code only.** All places that look at the buttons were read.

Pad routine: the controllers are read at bank 7 $DFA6. `$2D` = held, `$2E` = new.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret warp

- Bank 3 $AC22, at the end of a game: `$D4` = 1 (challenge), `$E3` = 1 (first game), `$0460` = 0 and `$045F` below $8D (the score, high and low byte): `inc EE`.
- Bank 7 $ECDB, start of the Tournament: `$EE` not 0 gives `$EF` = 5 (the round) and shows the pages at bank 2 $A574 and $A721 (SECRET WARP).
- `$EE` is cleared only together with the whole memory at the start of the console.

### Interview

Bank 3 $A2BA: answer `$08` = 2 adds 1 to `$04AE`. Bank 3 $A20B: `$04AE` = 3 takes the page $B104 instead of $B04B. $A178 has two sets of questions, chosen by `$DA`.

### Leave the table

Combinations with Select leave the table ($BE2A). The words CHEAT and SECRET stand in the texts of the menus (bank 2 $863D "CHEAT", between TOURNAMENT GAMES and GAME LENGTH): this is an ordinary line of the menu. No button code was found for it.

### Other places with more than one button

- bank 2 $BD8F: `lda 2D; and #14; cmp #14; bne BD9A; jmp BE2A; and #10; beq BDE7; lda 058C` (Select + Up)

### Words in the program

These words were found as text: CHEAT, SECRET. They can be part of an ordinary menu; see above.

Seen in MesenCE (31 December 2026): Speed Pool, `$075A`+2n = $20 (all balls gone) before the break and $AC1D = 01 in memory so that the game ends. Score $8C (140): `$EE` = 1. Score $8D (141): `$EE` = 0. Score 6 from the game itself: `$EE` = 1.
- `$EE` = 1 by hand before the Tournament: the page of the World Championship, the page SECRET WARP and `$EF` = 5. `$EE` = 0: only the regional qualifying, `$EF` = 0.
