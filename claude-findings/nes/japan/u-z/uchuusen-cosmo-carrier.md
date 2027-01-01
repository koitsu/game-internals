# Uchuusen Cosmo Carrier (J)

Uchuusen Cosmo Carrier (Japan).nes

- MD5: 5a73809501fa6d798b93cd7ba072ef76
- SHA1: ad669584776c76f3565ade1c1241778a8c7605a9
- SHA256: 6106f6a1cb640b0d4934dab33d5b3a6d6a5bd1155fc1aecfd49db071ea498827

## Secrets

None found. The button tests of the whole game were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 78, 8x16K PRG, 16x8K CHR. NMI $C2C0, RESET $C075, IRQ $C400.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 7 $D068. Buttons in `$0504`, `$AC`, `$A7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bank 7 $C04B is a small test of the makers: Select goes through the numbers 0 to 20, probably sounds. Nothing calls it, so a player cannot use it.

The same test also calls $C29D: with A held, a new press of B raises `$98` up to 7. Nothing else calls it.

The password (bank 0 $8BC3) is only checked and decoded; no special word is compared.
