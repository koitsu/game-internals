# Romance of The Three Kingdoms (U)

Romance of the Three Kingdoms (USA).nes

- MD5: ea5c4d5944df6917c84e5baa0ce634f4
- SHA1: e5e77ff3aa7c761b9f599e36f82d5a181388473e
- SHA256: 4d1a12eb1ee02096f794719de6d70a6315ffc3b8826c7db5f6324636b98a8f44

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

The script language of this game is explained in [koei/README-script.md](../../koei/README-script.md). `claude-findings/nes/koei/koei.py` decodes all its 468 routines.

Mapper 1, 16x16K PRG, CHR RAM. NMI $C0D5, RESET $C000, IRQ $C13F.
Status: **from code, not yet run.**

Pad routine: bank 15 $C22C, results in $6E/$6F. Most of the game is bytecode; it reads the pad through system call 6.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret codes found

Every caller of the pad call was listed with the values it compares. They are Start at the title ($8D4F) and menus using A, B and the directions. There is no button sequence and no unusual combination.

### Reset

No reset counter and no reset trick found.
