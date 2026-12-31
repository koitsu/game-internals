# Silkworm (U)

Silk Worm (USA).nes

- MD5: d4ba7c04c6b1ac317490f06edfbb139f
- SHA1: 357dac4290b17af85f78c3b304ea43b38e4e5f23
- SHA256: 602b1addf3c7a29fdf570200a9d33467ae513c55ee973d1a2cf9542b08775a07

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C103, RESET $FF80, IRQ $C106.
Status: **from code, not yet run.**

Pad routine: bank 7 $C276. Held buttons in $43/$45, previous in $44/$46 (controller 1/2).
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret codes found

### Other checks

| Where | What |
|---|---|
| Bank 5 $8532-$8629 | Title and vehicle choice: Up, Down and Select move, A, B and Start accept |
| Bank 5 $94F4 | Start skips a scene |
| Bank 3 $B983, bank 2 $B5B9 | Continue / end menus |
| $C2A3 | Start pauses |

### Reset

No reset counter and no reset trick found.
