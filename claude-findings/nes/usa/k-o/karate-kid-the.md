# Karate Kid, The (U)

Karate Kid, The (USA).nes

- MD5: 343701d20f74c8d9d1be186a0b000579
- SHA1: 746a07e5acd7caeeae13e0295079eb0f1a76be46
- SHA256: 42325315ec47c3c88f43963d9e58cc62b8ae3a8ad275a9c4b4f8ec44b50c7d28

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8269, RESET $8000.

Status: **from code, not yet run.**

Pad routine: $8500, `$86` and `$87`.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

### Other checks

| Where | Buttons | What it does |
|---|---|---|
| Title $EB8E, $EBE0 | Select, Up, Down, Start | choose one of three options, start |
| $855B | Start | pause |
| $82BE | A, B | skip a wait |
| $9F71, $A7A4 | D-pad, A, B | play |

### Reset

RESET looks for $36 in `$07FF`. If it is there, page 7 (the scores) is kept. No button check, no Reset counter.
