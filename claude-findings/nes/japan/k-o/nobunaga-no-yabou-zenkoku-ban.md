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

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

The script language of this game is explained in [koei/README-script.md](../../koei/README-script.md). `claude-findings/nes/koei/koei.py` decodes all its 500 routines.

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C0DA, RESET $C000, IRQ $C139.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$6E` / `$6F`; pad routine bank 15 `$C648`, system call 6 (through `$F1F2`). Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The game is Koei bytecode. It was taken apart with `claude-findings/nes/koei/koei.py`, and every call that reads the pad was read. They are menus with the directions, A and B, and pages that wait for any button. 41 of about 500 functions differ from the American version, [Nobunaga's Ambition](../../usa/k-o/nobunagas-ambition.md).

### Version: first release

23 functions differ from Rev 1. None of them has other button checks.

The addresses above the version section are those of `Nobunaga no Yabou - Zenkoku Ban (Japan) (Rev 1).nes`.
