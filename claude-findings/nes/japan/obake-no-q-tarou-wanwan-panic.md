# Obake no Q Tarou - Wanwan Panic (J)

Obake no Q Tarou - Wanwan Panic (Japan).nes

- MD5: 4047bf40ac438c6dfc8b86e20d246b03
- SHA1: 57aafc62abccd0cebe82c08f304aee80980bf119
- SHA256: 3622dade07869911238fbef2e1a7b1c15d7c58b9491605c0ba3f58c8eaadae44

## Secrets

None that a normal controller can do.

### Leftover: endless lives

With all four directions and A held on controller 1, together with a signal from the **expansion port** of the Famicom, the lives no longer go down. A normal controller cannot do this, because it needs opposite directions pressed together.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $82B7, RESET $8000, IRQ $8331.

Status: **read in the code.** Nothing was run.

`$F2` held. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

Bank 0 $83AC (checked during play, `$02FF`): `$F2` = $F1 and bit 1 of $4016 (the expansion port, not the microphone) put 0 in `$06FF`; at $8202 the lives `$4F` are then left alone.
