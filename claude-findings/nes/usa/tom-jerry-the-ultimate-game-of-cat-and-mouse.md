# Tom & Jerry - The Ultimate Game of Cat and Mouse! (U)

Tom & Jerry - The Ultimate Game of Cat and Mouse! (USA).nes

- MD5: 26856505d49d067ece52b169a3959147
- SHA1: 705c8b0886cd9eb37b898011815f66305d601449
- SHA256: 13c6f478367901754a857bc1ba53dfbd8e1c117c13761a45d9b094543cdd8cec

## Secrets

### Endless lives

1. On the title screen press **Right, Right, Up, Left, Up, Right, Down, B, A, Select**. A sound plays.
2. Press **Start** and play. In the game **99** stands in place of the number of lives, and you never lose one.

After a wrong button start the code again.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $07FD, RESET $E034, IRQ $07FA.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $E285. new `$2B`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: endless lives

On the title screen press **Right, Right, Up, Left, Up, Right, Down, B, A, Select** (bank 1 $85C6, table $A5F9). A sound plays and `$015A` = $FF. What you get:

- losing a life no longer takes one away ($F0D8: `dec $04A2` is skipped), so you have **endless lives**,
- two fixed tiles, 99, are drawn in place of the number of lives ($8194).

One wrong button starts the code over.

Seen in MesenCE (26 December 2026): with the code `$015A` = $FF, the game shows LIVES 99, and after losing a life `$04A2` was still 3. Without the code it went from 3 to 2. Nothing was set by hand. The sound was not checked.
