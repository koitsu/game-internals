# Time Zone (J)

Time Zone (Japan).nes

- MD5: 5b3b928816948eda2e1b15e62c14143c
- SHA1: 9b9a3b45700d891a62cb7859c5027e4c3f4d81e0
- SHA256: 88bb796506d09c7b8d6f115a5f64e35b8d5c585e35a34875cc8f181722ee288d

## Secrets

### 30 lives

Hold **A + B** on controller 2 and press **Reset**; keep holding for about a second. You start with 30 lives instead of 4.

Confirmed in the emulator: the number was 30. That it is the number of lives comes from the code.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FE73, RESET $FF6D, IRQ $ACF7.

Status: **read in the code; tried in MesenCE.**

`$07` new, `$09` held on controller 1, `$0A` held on controller 2. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Bank 1 $9B7F: `$0A` with both bits of $C0 puts $1E in `$CB`, otherwise 4.

### Test notes

With the buttons held through Reset: `$0A` = C0, `$CB` = 1E.
