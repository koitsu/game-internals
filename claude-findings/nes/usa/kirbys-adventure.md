# Kirby's Adventure (U) (PRG1)

Kirby's Adventure (USA) (Rev 1).nes

- MD5: a3dde61df4bc4ebce2a60c2cf869081e
- SHA1: 5c2810bca7659f3aeb4a993b1c38f228b0fc1c0e
- SHA256: a7a742f5288cd4ab220f530ee7c8d0e3714b8bf107e89c9bf03039217fec5829

Kirby's Adventure (USA).nes

- MD5: 15557e4b160880003b4d6b7ad8641c79
- SHA1: 57f02801d29d3ac1fb9da7294f0603c43a6f439f
- SHA256: 3d9850e4e08aaf4c0915109e2021e9590d4b854b14122169021896f69af1d145

## Secrets

### Restart the game

1. Hold **A + B + Select + Start** together for about a quarter of a second.
2. The game restarts, as if you had pressed Reset.

It is the same in both versions of the game.

Confirmed: tried in the emulator.

### Other secrets

No other secret button code was found in the parts of the code that check the buttons.

## Technical details

Mapper 4, 32x16K PRG, 32x8K CHR. NMI $C341, RESET $FFF0.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: $C301/$C32C. `$3A` held, `$3C` new, copies in `$E6`/`$E7`.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

I read all of the roughly 90 places that use the pad. Each looks at ordinary single buttons.

### Other checks

| Where | Buttons | What it does |
|---|---|---|
| $C384 | A + B + Select + Start held for 16 frames | restart the game, like Reset |
| Bank 28 $9061 to $90C1 | D-pad, A, B, Start | file select |

### Reset

No button check and no Reset counter.

### Version: PRG0

Same result. Of about 170 uses of the button variables only a few differ, in ordinary button checks (for example bank 12 $96DC in PRG1).

Seen in MesenCE (26 December 2026): the four buttons restart the game.
