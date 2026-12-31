# Barcode World (J)

Barcode World (Japan).nes

- MD5: 4de7f658d8a736550b8ee328b6ef515d
- SHA1: 44fbbe7537d75ccef5ef8f91cfdb45a3759e916c
- SHA256: 405e81783edeb8ddcfe162c11620d6356453b53c400ddbdb10d4560fbb1bb6e5

## Secrets

### Another card from the same barcode

1. When the game waits for a barcode, press **B** first (it clears what you pressed before). Then press one of these: **Left x4**, **Left, Left, Right, Right**, **Right, Right, Left, Left** or **Right x4**.
2. Then scan a barcode that the game accepts. You get a card with other numbers than usual, and each of the four codes gives another one.

For example, 4901234567894 normally gives HP 48700, ST 5200, DF 4300:

| Code | HP | ST | DF |
|---|---|---|---|
| Left x4 | 47600 | 4100 | 3200 |
| Left, Left, Right, Right | 36500 | 3000 | 2100 |
| Right, Right, Left, Left | 35400 | 2900 | 1000 |
| Right x4 | 29800 | 6300 | 5400 |

It is not always better: another barcode fell from HP 40100 to 1200. A barcode that the game refuses is still refused.

Confirmed: tried in the emulator. (The barcode reader was simulated.)

## Technical details

Mapper 69, 8x16K PRG, 32x8K CHR. NMI $E7CF, RESET $FA8F, IRQ $EBAA.

Status: **from code; run in MesenCE with a simulated barcode reader.**

Buttons: `$08` held, `$09` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Bank 7 $E5E4 stores the presses, $E703 compares them with $E749, $E74D, $E751 and $E755 and sets `$6005` to 1-4. Bank 6 $9736 puts code - 1 in `$6502` and 2 in `$6501` before the card is worked out.

### Emulator notes (December 2026)

`BAR=` in `tools/lua/keys.lua` plays a barcode as a Barcode Battler does (13 digits and "EPOCH", 1200 baud, bit 2 of $4017). The A press that opens the screen is stored as the first of the four presses, so B is needed first.
Without a code 4987654321094 gave 40100 / 7600 / 8900, with Left x4 1200 / 8700 / 9000. 4902102072618 and 4500000000009 were refused with and without a code.
