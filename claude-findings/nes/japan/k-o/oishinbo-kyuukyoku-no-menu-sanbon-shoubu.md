# Oishinbo - Kyuukyoku no Menu Sanbon Shoubu (J)

Oishinbo - Kyuukyoku no Menu Sanbon Shoubu (Japan).nes

- MD5: 3e9f36b5ffee27bdb35828b42f9affcd
- SHA1: dc380990a00d8eb8f9148901b3fd62f27cf2ca72
- SHA256: 1106078dc7d5ddebf007aef0814ff17838fa94aa47da31940cbae7bc2a70a9b9

## Secrets

No secret that you can use was found. The buttons are used for ordinary menus, one at a time, and controller 2 is never used. The password was read too: it has a checksum, and no password is special.

The makers left a page in the program that shows the pictures or scenes by number, 0 to 99. Nothing in the finished game opens it.

Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C1D8, RESET $C000, IRQ $C25A.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: bank 7 $D142, called at $D181.

### Buttons, read by hand

Held buttons are in `$22`/`$23`, new presses in `$26`/`$27`. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

`$26` is used in only 10 places: bank 0 $B0A6, $B70A and bank 7 $CEC9, $D01F, $D71B, $D843, $DE23, $EDF2, $EE10 and the pad routine. All are menus that test one button. `$27` (controller 2) is never used.

### The makers' page

Bank 7 $CEC2: Up and Down change the number in `$02BF` by 1, Right and Left by about 10, and the picture with this number is drawn. Start leaves. $CABB goes there when `$02BE` is not 0. Only $D785 writes a 1 to `$02BE`, and no call, jump or table with this address was found. It stands right behind the routine for Select ($D773), so it was probably the work of another button once.

### The password

Bank 0 $B4AD undoes the mixing of the 20 letters, tests two sums and then takes the values out. It compares with no fixed word.
