# Barcode World (J)

Barcode World (Japan).nes

- MD5: 4de7f658d8a736550b8ee328b6ef515d
- SHA1: 44fbbe7537d75ccef5ef8f91cfdb45a3759e916c
- SHA256: 405e81783edeb8ddcfe162c11620d6356453b53c400ddbdb10d4560fbb1bb6e5

## Secrets

### Cards without a barcode

1. When the game waits for a barcode, press one of these: **Left x4**, **Left, Left, Right, Right**, **Right, Right, Left, Left** or **Right x4**. **B** clears it.
2. Then scan any barcode. The game takes one of four special cards instead. Which ones is not known.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 69, 8x16K PRG, 32x8K CHR. NMI $E7CF, RESET $FA8F, IRQ $EBAA.

Status: **from code.** Nothing was run.

Buttons: `$08` held, `$09` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Bank 7 $E5E4 stores the presses, $E703 compares them with $E749, $E74D, $E751 and $E755 and sets `$6005` to 1-4. Bank 6 $9736 uses it as card 0-3 of kind 2.
