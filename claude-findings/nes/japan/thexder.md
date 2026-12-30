# Thexder (J)

Thexder (Japan).nes

- MD5: 6e5c326003c5785db6894d0e3e8c5538
- SHA1: 705db0064f96f3b3ccdfe498b0c5a0b1fe5a8e2a
- SHA256: d047d6bd011eb1868190660955451f5f6cec7a14271024a2123b14a8504abcf9

## Secrets

### Names of the makers

1. On the title screen press these 25 directions on controller 1:
   - **Up, Right, Down, Left, Up, Right, Down, Left,**
   - **Up, Left, Down, Right,**
   - **Up, Right, Down, Left, Up, Right, Down, Left, Up, Right, Down, Left, Up**
2. A page appears: PROGRAMMED BY MOTO KANAYAMA, SHOJI SATOH. CREATED BY HIBIKI GODAI, SATOSHI UESAKA.

Roll from one direction to the next without letting go of the pad. After a pause or a wrong direction start again.

Confirmed: tried in the emulator.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $8729, RESET $93E3, IRQ $87D2.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 0 $97E0. `$91`-`$95`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: the names of the makers

On the title screen press these 25 directions on controller 1 (bank 0 $8F81, table $9083):

**Up, Right, Down, Left, Up, Right, Down, Left, Up, Left, Down, Right, Up, Right, Down, Left, Up, Right, Down, Left, Up, Right, Down, Left, Up**

The screen is cleared and a page appears ($8FA7):

```
PROGRAMMED BY  MOTO KANAYAMA, SHOJI SATOH
CREATED BY     HIBIKI GODAI, SATOSHI UESAKA
```

One wrong direction starts the code over.

Seen in MesenCE (26 December 2026): the page appears if the directions follow each other without a gap. With a pause between them the code starts over.
