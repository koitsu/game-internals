# Famicom Meijin Sen (J)

Famicom Meijin Sen (Japan) (Rev 1).nes

- MD5: 4f6242ad8df4b176851b800a948dff75
- SHA1: ba3a4627149041d443b49ca2df2cf2dde88ea538
- SHA256: 367d5a583c7e8be9cc8f780a183ebae835b7188468e370d60dcba5c54e501252

Famicom Meijin Sen (Japan).nes

- MD5: 661e489f77220e1a3da3f67728828521
- SHA1: 2c16282c287252b5c6f1698aa5efd8bc5d8b4233
- SHA256: b4ee84ed3475468ee2a40e04bdbd19067e725ba8a0f73f6978101e9d4ca015cc

## Secrets

### Erase all records

**This deletes what you have saved.** Hold exactly **A + B** on both controllers while you switch on.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C1DA, RESET $C026, IRQ $FFFF.

Status: **from code.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C2B4. Buttons in `$31`, `$2F`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Bank 7 $E144 (Rev 1): $2F = 3 for both controllers sets up the memory of the battery again. In the first version the same reset block is at $E156; its button check was not read line by line.
