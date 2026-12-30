# Route-16 Turbo (J)

Route-16 Turbo (Japan).nes

- MD5: d6b632dd54713077ccbd28150feda8d4
- SHA1: 94a57b4d3d7033bacfa0ac9b0b0adaf03bdfd5ea
- SHA256: 20cb0d8e549a629bc853b6fb22b83cf78bc75d38e9b327455394d3538e60548b

## Secrets

### Hidden picture with the makers

1. Soon after the title screen appears, press **Up, Up, Up, Left, Left, Left, Down, Down, Down, Right, Right, Right, B, B, B, Start**.
2. A hidden page scrolls in: PROGRAMED BY TWINCAM-16, CR-X, FAIRLADY Z. The makers used the names of engines and cars. Then the title comes back.

After a wrong button the code does not work until the title screen comes again.

Confirmed: tried in the emulator.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $82FB, RESET $8000, IRQ $FFF9.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 0 $83C0. new `$0630`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: a hidden picture

On the title screen press **Up, Up, Up, Left, Left, Left, Down, Down, Down, Right, Right, Right, B, B, B, Start** (bank 0 $89E8, table $8A48).
The game switches to its second screen page, scrolls it in line by line, waits and goes back ($8A15). What is drawn on that page I did not find in the code.

A wrong button blocks the code until the title screen comes again.

Seen in MesenCE (26 December 2026): the hidden page says **PROGRAMED BY TWINCAM-16, CR-X, FAIRLADY Z**: the makers, under the names of engines and cars. Enter the code soon after the title appears.
