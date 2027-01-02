# Pro Wrestling (U) (PRG1)

Pro Wrestling (USA) (Rev 1).nes

- MD5: c9cf57063fef0b890e5182231d9cc6c6
- SHA1: e1437af504130adc53672f8b17f4d866e36c4c54
- SHA256: 699b04d41b194f19a5d8bd188d241ecfd2bfe53a275989d755fa6d69d9a42abc

Pro Wrestling (USA).nes

- MD5: e9448c63447046374bb6aa0c81cab9c9
- SHA1: ac1a0ec1ae03355aa871657f309878bdb010b097
- SHA256: cf3aa95f81cf693dc1e2d488cc35929eddd6ffd9cef3abfbf9b4be68c2a3635a

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 2, 8x16K PRG, CHR RAM. NMI $FCBC, RESET $FBB0, IRQ $FFF0.

Status: **from code, not yet run.**

Pad routine: bank 7 $CC00, reads until two readings agree. Controller 1 held $3C, new $3D; controller 2 held $3E, new $3F.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

All reads are menus, pause and moves.

### Other checks

| Where | Buttons | What it does |
|---|---|---|
| Bank 6 $8039 | Start | Skips the title |
| Banks 2, 4, 5 $80D5 | Select, Start | One or two players, start |
| Banks 2, 5 $8A67 | all | Moves in the ring |
| Bank 7 $D4C0, $D4E0 | Start | Pause and unpause |

In the unpause test ($D4E0) 14 bytes were overwritten with `nop`. Something else was tested there once, but it can't be told from this ROM what it was. What is left tests only Start.

### Reset

$FBB0 clears RAM from $0005 up to $06FF. No warm-boot check.

### Version: PRG0

Same result. Only 9 different places of data, repeated in three banks, and none of them is about buttons.

### The Japanese version

[Pro Wres (J) (disk)](../../japan/p-t/pro-wres-fds.md) tests the buttons in the same way. No secret was found there either.
