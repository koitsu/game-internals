# Faxanadu (J)

Faxanadu (Japan).nes

- MD5: 98302eb2926c898b046bcbc87c1a1cf5
- SHA1: 2f3788f36bddd61c64c554ea64f3eda1ed373e65
- SHA256: 57e1c1a5ffc9fcfa36bf71aebf07eb8e7351baa8303418decb02b7b48b305a07

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

An unused level select is left in the game, as in the American version. It cannot be opened with the controller.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C999, RESET $C913, IRQ $C9D5.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 15 $CA49. `$19` new, `$16`/`$17` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

| Where | What it does |
|---|---|
| Bank 14 $BA65 | Up+B: magic |

### Leftover: level select

$DF99 is the same unused level select as in the American version.
