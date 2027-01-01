# Ishin no Arashi (J)

Ishin no Arashi (Japan).nes

- MD5: d6106e15ccf4ae67e8295a37c1129c43
- SHA1: bd59a75ebf67aa3be26d16938d9489d188e7c5f0
- SHA256: fddda5efb007e29c2defe8004b13817c53db5fd8fde61d3e40570e94ae44e9d5

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

The script language of this game is explained in [koei/README-script.md](../../koei/README-script.md). `claude-findings/nes/koei/koei.py` decodes all its 690 routines.

Mapper 5, 16x16K PRG, 16x8K CHR. NMI $F62D, RESET $F500, IRQ $FF46.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$6E` / `$6F`; pad routine bank 15 `$F98C`, system call 15 (through `$EF68`), used by `$C4D8`, `$C502` and `$C81C`. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The game is Koei bytecode. It was taken apart with `claude-findings/nes/koei/koei.py`, and every call that reads the pad was read. Start skips the opening (bank 1 `$8003`, `$8168`). Select in the list at bank 3 `$B4C3` takes the last entry. The rest are menus.
