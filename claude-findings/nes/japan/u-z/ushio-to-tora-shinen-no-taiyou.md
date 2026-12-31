# Ushio to Tora - Shinen no Taiyou (J)

Ushio to Tora - Shinen no Taiyou (Japan).nes

- MD5: 6ef40979664615152a527206c9bdb351
- SHA1: 758a59397034d286badabb283770d1eafd56a3f4
- SHA256: ade58b4d9c392e575e040794f0eccc2615fe98f7f4e6c124b6ca18d9b041523b

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $C006, RESET $FFE0, IRQ $C003.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$7F`, `$80`, given back in A by the routines from $FE60 on. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bank 1 $A0D5 looks for the word pixel in the save RAM as a mark of a saved game.
