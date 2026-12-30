# Saiyuuki World (J)

Saiyuuki World (Japan).nes

- MD5: 01e8594637accca56e7d1a2e63906db5
- SHA1: a54a1526a7fde2d61958b1dd45e076716718a94b
- SHA256: 4b05f6accedb28405a9bd713a806ed9954b2bad97ff29849afe085f9c9c35ccd

## Secrets

### Rich start and flying

1. On the title screen press **Up, Down, Up, Down, A**.
2. Press **Start**. You begin with much more than usual, probably equipment and money or lives.
3. In the game hold **Up + A + B**. You rise into the air as long as you hold them, even out of the picture and into other places.

Confirmed: tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C100, RESET $FB2B, IRQ $BBA8.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $C136. held `$FF`, new `$0100`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: rich start and flying

On the title screen press **Up, Down, Up, Down, A**, then Start (bank 6 $8093, table $80AF). Bit 0 of `$FC` is set. What you get:

- You start with much more: `$010B`-`$010E` get 4 or 5 each, and `$0116`-`$0118` get 2, 3 and 99 ($D89E). I take them for equipment and money or lives.
- In play hold **Up + A + B** and you **rise into the air** as long as you hold them ($DAF0).

Seen in MesenCE (26 December 2026): with the code `$010B` = 5, `$0116` = 2, `$0117` = 3 and `$0118` = 99; without it all four are 0. Up + A + B lifts the hero out of the top of the picture.
