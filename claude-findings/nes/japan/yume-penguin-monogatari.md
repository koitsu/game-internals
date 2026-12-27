# Yume Penguin Monogatari (J)

Yume Penguin Monogatari (Japan).nes

- MD5: 4dca72063fb2453b6d79f3e927c8ef5c
- SHA1: 7cb7eec5650c1327c2619a14f497ba0af06e185c
- SHA256: 757cd3bee41af346cfb8d872b9ed8cee8363cc224192c82cecbc373f8b02cca9

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

- In a stage that you have already seen, **A** or **B** skips the scene.
- The game checks itself for changes. A changed copy starts as hard as if you had finished the game several times.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F8CD, RESET $F814, IRQ $D17E

Status: **from code, not yet run.**

Pad routine: bank 7 $D706. New $38/$39, held $3A/$3B.
Bits: A 80, B 40, Select 20, Start 10, Up 08, Down 04, Left 02, Right 01.

### Result: no secret codes found

### Not a button code: changed copies are punished

At start-up the game adds up part of its own data, its code and its graphics ($D424-$D4BC). If a sum is wrong, $07EA becomes 6 instead of 0, and every new game starts with $07E3 at 6. That is the number of times the game has been finished, so a changed copy starts out as hard as after many rounds. The normal limit is 5 ($BB9B).

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| $E02D | Select, Up, Down | title menu |
| $DF9F | A or Start | picks |
| $E121 | Start | pause |
| bank 1 $9148 | A or B | skips a scene in a stage you have already seen |
| bank 1 $93B8 | Start | goes on |
