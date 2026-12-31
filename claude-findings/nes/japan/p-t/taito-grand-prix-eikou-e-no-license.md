# Taito Grand Prix - Eikou e no License (J)

Taito Grand Prix - Eikou e no License (Japan).nes

- MD5: 4414f12417ac00eb9dc35a815ddfd64f
- SHA1: d43088d09de229c6abdb34624f616edd6edfbf7b
- SHA256: ebf6dc0f486c2105f83f4d0127f01fbb23a5928a4be68270df092771adf98169

## Secrets

### Start as a class A driver

1. Choose なまえとうろく and type the name **MAX502KM**.
2. Choose とうろく (Select goes to that line).

The name is taken away again, but you start with **rank A** and **5000 points**.

Confirmed: tried in the emulator.

## Technical details

Mapper 80, 8x16K PRG, 16x8K CHR. NMI $E298, RESET $E220, IRQ $E220.

Status: **read in the code; tried in MesenCE.**

Pad routine: the controllers are read at bank 7 $E489. Buttons in `$10`, `$00`, `$02`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Bank 6 $83CB ($A3CB when it runs) compares the name (`$07B1`) with the 8 letters MAX502KM at $8410 ($A410).
- If it is the same: `$073B`, `$073C`, `$073E` = 0, `$073D` = 50 (points), `$073F` = 41 (rank "A"), and the name `$0733`-`$073A` is filled with dots (82).

### Seen in MesenCE

The name was typed with the buttons. The menu then showed RANK A, MONEY 0, POINT 5000.
