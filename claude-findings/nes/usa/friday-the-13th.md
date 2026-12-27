# Friday the 13th (U)

Friday the 13th (USA).nes

- MD5: 0dcbc3994e5f4ae7eb0cca32e54398a3
- SHA1: 8e79948042cbe4c1f03f432c5d99e25f6a07feb5
- SHA256: 87b331504a0f6f7b97d29e3422ff761b5559f49d47e13a9a91a12e6c10bd5ac1

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $80B7, RESET $8000.

Status: **from code, not yet run.**

Pad routine: bank 0 $81B1. `$2D` held, `$0574` new. A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.
Controller 2 is read into `$2E`, but nothing uses it.

### Result: no secret codes found

No routine compares a series of presses, and no check wants an unusual combination.

### Other checks

| Where | What it does |
|---|---|
| Bank 1 $E531, $E5B7, $E5CF | Title and opening: Start only |
| Bank 0 $AF32 | Start pauses (not during certain moves) |
| Bank 0 $BC36 | In cabins: Up moves forward, Left/Right turn, Select leaves, Start opens the menu |
| Bank 0 $BE21 | Down + Left/Right in the fight with Jason: duck to that side |
| Bank 1 $EA42 | Cabin menu: Up/Down choose, A selects, B leaves |

### Reset

RESET adds up all of memory to get a random seed (`$31`) and clears it. No button check, no Reset counter.
