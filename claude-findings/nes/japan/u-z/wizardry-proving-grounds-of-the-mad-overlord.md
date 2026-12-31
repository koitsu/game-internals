# Wizardry - Proving Grounds of the Mad Overlord (J)

Wizardry - Proving Grounds of the Mad Overlord (Japan).nes

- MD5: eacf050441758fa0f908e8a7af00bd8a
- SHA1: 1ea771d6670d9044894daad01fac4817b51e150d
- SHA256: 9db23ff74f6f7cb52e9148cd66ef57b55290f692883966ad2489d96c4d6e4615

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C06B, RESET $C003, IRQ $C1CB.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $C0AC. new `$14`, held `$18`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button codes

There is no table of buttons and no counter of correct presses.
