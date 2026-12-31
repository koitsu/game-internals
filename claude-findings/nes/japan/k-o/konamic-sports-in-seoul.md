# Konamic Sports in Seoul (J)

Konamic Sports in Seoul (Japan).nes

- MD5: e7c0362918ad341efccc67707229f2fa
- SHA1: 71eddec990f0fa9d7f4edb9c424ebd8fb381baa0
- SHA256: 406ff9edc9af732c6247a6c203eff601c6eb5c7ee059aa8952f8084df830aa61

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C047, RESET $C001, IRQ $C11E.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $CDD6. Buttons in `$6D`, `$88`, `$89`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The comparison at bank 3 $A548 is between the state of a thing in the game and a list of end states, not buttons.
