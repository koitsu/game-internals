# Sangokushi (J)

Sangokushi (Japan) (Rev 1).nes

- MD5: a237c24df13d1bf345ff668789b7d485
- SHA1: a4137b69392bfc00e4bffe1676b4230c6331696a
- SHA256: aeb7aa3b2a80117278478007c8002ac65eecc606c4517fb13f99492820947936

Sangokushi (Japan).nes

- MD5: 4453f00f6abfeeb5eeaab805fdac3c8f
- SHA1: 1ca9bf05abf56d0d64a9ae09a14280f8591cd672
- SHA256: e77a1bfb16aa86baafa3a068f51e24283b2fee3143b80f2f61d98e67b9237a3d

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

The script language of this game is explained in [koei/README-script.md](../../koei/README-script.md). `claude-findings/nes/koei/koei.py` decodes all its 470 routines.

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C0D6, RESET $C000, IRQ $C140.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$6E` / `$6F`; pad routine bank 15 `$C604`, system call 6 (through `$FA66`). Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The game is Koei bytecode. It was taken apart with `claude-findings/nes/koei/koei.py`, and every call that reads the pad was read. Start is tested on the title (bank 0 `$8CC1`); the rest are menus. The American version is [Romance of the Three Kingdoms](../../usa/p-t/romance-of-the-three-kingdoms.md).

### Version: first release

All 470 functions are the same as in Rev 1.

The addresses above the version section are those of `Sangokushi (Japan) (Rev 1).nes`.
