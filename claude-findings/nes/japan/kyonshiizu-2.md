# Kyonshiizu 2 (J)

Kyonshiizu 2 (Japan).nes

- MD5: 59c95f73787b3621633f9c5453a96124
- SHA1: f58deb6e0769d2360b08e1cf03316267d06db3f7
- SHA256: 4fbf02411b66f8e4cdff16219612fc8aa804ec12f2e2ce19235afbccdaeaf4a2

## Secrets

No secret button code that works was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

A long button code for a short text is left over in the game, but it does nothing.

## Technical details

Mapper 80, 8x16K PRG, 16x8K CHR. NMI $FFEE, RESET $F000, IRQ $FFF9.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $FB2B. new `$04`, held `$05`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Unused code

Bank 4 $B070 looks for **Up, Down, Down, Left, Left, Left, Right, Right, Right, Right with A + B held** (table $D15F) and would then show a short text.
Nothing calls this routine. The addresses it uses ($CDD4, $D0EE) no longer point to code, so it is left over from an older build and does **nothing** in the game.

### Result: no working secret button codes

There is no other table of buttons.
