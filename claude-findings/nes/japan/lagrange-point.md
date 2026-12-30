# Lagrange Point (J)

Lagrange Point (Japan).nes

- MD5: 363594c901eedb0ba16be97ea193f41f
- SHA1: 750b7ea5b31a303f9bea37f4e4749958e48e675a
- SHA256: 843cfa8d691879dee4436dd57494bdc0e583fa93f79a806a1891042a91ed69c1

## Secrets

### Another set for each character

When you get certain things in this game, it works out again which of them each character can use. If you hold a combination on two controllers at that moment, it uses a different set for every character. Some characters get things that they cannot normally use, and lose others.

1. On controller 1 hold **A** and **Select**. On controller 2 hold **A** and **B**.
2. Keep holding them while you get the new thing.

It is not known what the game calls these things. The next time you get one without the buttons, the normal sets come back.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 85, 32x16K PRG, no CHR ROM. NMI $EA19, RESET $E92D, IRQ $E2AA.

Status: **one secret found by reading the code.** Nothing was run in that part of the game.

Pad routine: the controllers are read at bank 31 $F1CF. Buttons in `$FC`, `$F4`, `$01`, `$42`, `$035A`, `$00`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

`$F4` holds the buttons of controller 1 and `$F5` those of controller 2.

- Bank 27 $8511 calls bank 18 $9D9E after the player gets item `$9C` or higher. It sets the bit for that item in the list at `$6080`.
- Bank 18 $9DC9 then fills ten lists, one per character, at `$60C7`, `$60F2`, `$611D` and so on. It combines the owned bits with a table at $9F21, 6 bytes per character.
- $9DE4: if `$F4` = `$A0` (A+Select) and `$F5` = `$C0` (A+B), the table pointer is moved 3 bytes on, so every character gets the second half of their row.
- $9EA6 only uses the first 17 bits, in groups 0-4, 5-7, 8-10 and then one by one, and takes the highest owned one of each group.

With everything owned, the lists would be (numbers = item minus `$9C`; the second list is with the buttons):

| Character | Normal | With the buttons |
|---|---|---|
| 0 | 1, 11, 12, 13 | 3, 11 |
| 1 | 0, 16 | 0, 5, 13, 16 |
| 2 | none | 0, 11, 12 |
| 3 | none | 0, 16 |
| 4 | 3 | 3, 6 |
| 5 | 2, 12, 14 | 2, 12, 14 |
| 6 | 7, 11, 13 | 7, 11, 13 |
| 7 | none | 3, 11 |
| 8 | 4, 10 | 4, 10, 15 |
| 9 | 4, 15 | 4, 9, 15 |
