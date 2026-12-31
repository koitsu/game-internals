# Super Mario Bros. + Duck Hunt + World Class Track Meet (U)

Super Mario Bros. + Duck Hunt + World Class Track Meet (USA) (Rev 1).nes

- MD5: d762f2f94bfb324d8e061d80cab56542
- SHA1: 9df03bebfc77a1d4908093efb31808b6dbd5a0a4
- SHA256: dc7f6461b5482af8ca6ebab324b353f34819abb79ee2ca1fe80a62353a63b66e

Super Mario Bros. + Duck Hunt + World Class Track Meet (USA).nes

- MD5: 7a14ef6193c6e9a1189be0809806e479
- SHA1: 1bc711248ac1b890e490f6c97c5edd9f375875bd
- SHA256: 95a87a62aaa14205f95e6b34b9c82aa178a81601e88793a6178dec4674d0d921

## Secrets

### Continue in the world you died in

Super Mario Bros.: after a game over hold **A** on the title and press **Start**. You begin at the first level of the world you died in.

Confirmed in the emulator: the world was set by hand.

### Choose the world after finishing the game

Super Mario Bros.: after the ending in world 8 press **B**. On the title each press of **B** now changes the world.

Not tried in this version. It works in the single cartridge, and the code is the same.

## Technical details

Mapper 1, 8x16K PRG, 8x8K CHR. NMI $E001, RESET $E037, IRQ $E000.

Status: **from code; checked in MesenCE on 2026-12-26.**

Buttons: `$06FC`/`$06FD` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Super Mario Bros.

The code is the same, at the same addresses, as in [Super Mario Bros.](../../multi/super-mario-bros.md).

Seen in MesenCE (2026-12-26): with `$07FD` = 4, A + Start began in world 5 (`$075F` = 4).
