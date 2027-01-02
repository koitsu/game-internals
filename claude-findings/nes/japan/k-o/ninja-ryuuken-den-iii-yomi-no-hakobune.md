# Ninja Ryuuken Den III - Yomi no Hakobune (J)

Ninja Ryuuken Den III - Yomi no Hakobune (Japan).nes

- MD5: a8d77743df2299776bd5d4662a0c5a66
- SHA1: 3b3fe080fde5c35a1fc53756b66eef1a9103d0a1
- SHA256: a3d0ba6ba4d28dcf882978136ad14ae6ba4edc1a6a03c8c8614d803d283e74e0

## Secrets

No secret that you can use was found. The game has a sound and stage test of the makers, but it is switched off for good in the finished game. No buttons can open it.

The code for 99 continues of the American game, [Ninja Gaiden III](../../usa/k-o/ninja-gaiden-iii-the-ancient-ship-of-doom.md), is not in this version.

Nothing was tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C698, RESET $FFE0, IRQ $C7B9.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: bank 7 $C67E. Held buttons in `$12`, new ones in `$13`. Controller 2 is not read.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Sound test that may not be reachable

Bank 2 $ADA2 has the controls of a sound test screen. No way to it was found.

### Other places with more than one button

- bank 2 $ADA2: `lda 12; cmp #81; beq ADBD; cmp #82; beq ADCD; cmp #41; beq ADDD; cmp #42` (A + Right)

### The sound test is switched off

Correction: "no way to it was found" can be made exact. The test cannot be reached.

- After a reset the game goes to bank 2 $AD1B (`jmp $AD1B` at bank 7 $CCE3). The first thing there is `bit $FFF9; bvs $AD40`. `$FFF9` is a byte of the ROM with the value $70, so bit 6 is always set and the test is always skipped.
- Without the skip, the loop at $AD99 would run: d-pad changes `$F8`, Select plays the number (written to `$0700`), Start leaves and puts `$F8` into the stage number `$5F`.
- The same byte also switches off a debug switch in the pause (Select toggles `$9C`, bank 7 $CD0E) and is used as a stage limit at bank 2 $86DC.

### Compared with the American game

- The title is at bank 2 $A9F5. It tests only Select, Up and Down to change the line (`$13` and $2C at $AA05) and Start ($AA18). The American test for A + B + Select + Up + Left ($FA) is missing, and `$ED` to `$EF`, which hold the number of title screens and of continues there, are not used at all.
- The sound test and the switch in the pause are the same in both, and the byte at `$FFF9` ($70) switches them off in both.

The other uses of the buttons are ordinary: walking, jumping, the sword and the pause.
