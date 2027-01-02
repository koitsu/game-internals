# SD Gundam - Gundam Wars (J)

SD Gundam - Gundam Wars (Japan) (Datach).nes

- MD5: 3baf3e821940b9d8c02068ffecb01299
- SHA1: 63d2cf284cb17060616850e45404ba76bb175526
- SHA256: db7b5863a551363245c0df770169e48180dcbd7cd908f8208c43b96b7c71e3ce

## Secrets

None that a player can reach. The makers left a test page for fights in the game: you choose two attacks by their numbers, 1 to 60, and the kind of ground, and watch the fight. We found nothing that opens it.

This is from the code only. Nothing was tried in the emulator.

## Technical details

Mapper 157, 16x16K PRG, no CHR ROM. NMI $D218, RESET $C001, IRQ $D3FE.

Status: **read in the code; only a test page that nothing opens was found;** every use of the button variables that the tools find was read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 15 $D7C8. New buttons in `$40`, held ones in `$41`; `$43` and `$44` for controller 2. $D266 puts both controllers together.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### The test page

Bank 13 $9599 runs the fight. Its step `$6D` chooses from five routines at $95AF: 0 = prepare ($95B8), 1 = **the test page** ($9C90), 2, 3 and 4 = the fight.

On the test page ($9CCB) held Up and Down change the number `$0601`,x from 1 to 60, Select goes through the 15 kinds of ground in `$A8`, and A goes on to the fight.

Bank 15 $C96B starts this part with `$6D` = 0, or 2 if `$62` is 3 (probably the demo). The steps inside it write 3 ($981E, $9D3A) and 4 ($99CF). No write of 1 was found.

### Other places

- Bank 15 $D2F7: Start leaves the part with `$62` = 3 (probably the demo).
- The other tests are menus and the choices in a fight.
