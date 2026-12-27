# Nobunaga no Yabou - Zenkoku Ban (J)

Nobunaga no Yabou - Zenkoku Ban (Japan) (Rev 1).nes

- MD5: 76cabb858e233bfab9f3891614e11d1f
- SHA1: 0c56a73d76ecb2cad6d0cb1e1f6bb5f2ab771149
- SHA256: acddfe5360cefca9615bc9963d530efa05de126c8564ea2f3fc82cc2c810fc67

Nobunaga no Yabou - Zenkoku Ban (Japan).nes

- MD5: 48722be19eb65e83b1c675c117be28c6
- SHA1: e7481092beba2f4074743e7d90534c342d4071b4
- SHA256: 7d2eba1d5b8621d6c797bdc676e5a8a44732d61435596f914016ceedf729531c

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C0DA, RESET $C000, IRQ $C139.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C648. Buttons in `$68`, `$69`, `$6E`, `$6F`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C0DA, RESET $C000, IRQ $C139.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Nobunaga no Yabou - Zenkoku Ban (Japan) (Rev 1).nes`.
