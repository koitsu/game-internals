# Ikki (J)

Ikki (Japan).nes

- MD5: 4ce9118e56552e18406295a5738ef754
- SHA1: 1995d5c0cd6ad3c34b70a4d0a3bb6685021eeecb
- SHA256: 448a05737a18c75bf1bdd78cd8b647484b1c7a1ee213741ad45476b7daa2e043

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $83FF, RESET $8000, IRQ $8472.

Status: **from code, not yet run.**

Pad routine: the controllers are read at $C683. `$B4`/`$B5` new, `$B6`/`$B7` held.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret codes found

| Where | What it does |
|---|---|
| $C5B1 | Start pauses; in the demo Start or Select goes to the title |
| $E755 | Title: Select chooses the players, Start begins |
