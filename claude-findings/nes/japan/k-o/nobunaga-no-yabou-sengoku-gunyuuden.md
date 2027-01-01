# Nobunaga no Yabou - Sengoku Gunyuuden (J)

Nobunaga no Yabou - Sengoku Gunyuuden (Japan) (Rev 1).nes

- MD5: 6e36fdf649d61dd164efeab64e244ae4
- SHA1: fd774a649bf590f8baa59ad27a91d7679931d796
- SHA256: 5c97099a37db0c86617e6abe0e368b2eed6b9d6beef8287e42d08754c33363e5

Nobunaga no Yabou - Sengoku Gunyuuden (Japan).nes

- MD5: 8adaa80376cf17ed124e9b56805bf452
- SHA1: 6dc9754f2f20e671f462cf8830036d8d23cf5a2f
- SHA256: 5443eaf056640ebde4b3d79ccd43335affbe055a03e5f6dde813d56dddb6bb4c

## Secrets

### Music test

1. Let the opening run without pressing anything, until the daimyo are introduced one after the other.
2. Press **Select**. PUSH START KEY appears.
3. Press **B** and hold it for a moment. "MUSIC NO =" and a number appear.
4. **A** goes to the next piece, **B** to the one before. **Start** goes on to the game.

Confirmed: tried in the emulator with the first release. Rev 1 has the same code.

## Technical details

The script language of this game is explained in [koei/README-script.md](../../koei/README-script.md). `claude-findings/nes/koei/koei.py` decodes all its 863 routines.

Mapper 5, 16x16K PRG, 16x8K CHR. NMI $F62D, RESET $F500, IRQ $FF22.

Status: **read in the code; the music test was run in MesenCE (first release).**

Pad routine: bank 15 `$F989`. Programs get the pads with system call 15 (through `$EE29`) by `$C5D0`, `$C5FA` and `$C898`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

The game is Koei bytecode. The opening is the function at bank 8 `$920C`. The music test is its part at `$9513`-`$9577`; it knows A (01), B (02) and Start (08).
It is the same secret as in the American version, [Nobunaga's Ambition II](../../usa/k-o/nobunagas-ambition-2.md), at another address.

Seen in MesenCE: MUSIC NO = 0, then 2 after A twice, 1 after B, and Start leads to the choice of a new or a saved game.

All other calls that read the pad are ordinary: menus, the map, yes and no, waiting for a button.

### Version: first release

8 of the bytecode functions differ between the two ROMs. The opening is not one of them, so the music test is the same.

The addresses above the version section are those of `Nobunaga no Yabou - Sengoku Gunyuuden (Japan) (Rev 1).nes`.
