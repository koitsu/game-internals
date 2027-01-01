# Sangokushi II (J)

Sangokushi II (Japan) (Rev 1).nes

- MD5: bfbaf67a0514cfc4003251cf73cc72d8
- SHA1: 3c416f68398616c24627297921ce5583485c561f
- SHA256: 5c6221dae58de508bb05b7180feee12297936705f4a52f53194e35f2b1faa784

Sangokushi II (Japan).nes

- MD5: a2cf90e39ca8c9a2a6df8f59570759a5
- SHA1: c1e3328850d6d5d5fa516449a5b92dce4b44224f
- SHA256: 016e3922595c54298e539de70bdef4c3c6095aca5f88304d3c71ceae40f6e9a2

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

The script language of this game is explained in [koei/README-script.md](../../koei/README-script.md). `claude-findings/nes/koei/koei.py` decodes all its 1166 routines.

Mapper 5, 16x16K PRG, 32x8K CHR. NMI $F62D, RESET $F500, IRQ $FF06.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: pad routine bank 15 `$F98C`, system call 15 (through `$EE93`). Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The game is Koei bytecode. It was taken apart with `claude-findings/nes/koei/koei.py`, and every call that reads the pad was read. Start skips the opening (bank 9 `$809C`, `$80BE`). Select in the list of orders (bank 0 `$B972`) is a normal function of the game, as in the American version, [Romance of the Three Kingdoms II](../../usa/p-t/romance-of-the-three-kingdoms-ii.md).

### Version: first release

Its button checks are the same as in Rev 1.

The addresses above the version section are those of `Sangokushi II (Japan) (Rev 1).nes`.
