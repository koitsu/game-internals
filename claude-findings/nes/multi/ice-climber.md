# Ice Climber (UE)

Ice Climber (USA, Europe, Korea) (En).nes

- MD5: 4a140974854a221e1d3a93d9e871e79a
- SHA1: 7309ba29c5bdfe088302e107eb4f7c9e67c8cd32
- SHA256: 491898c9b0bf6b242d08bb0841141ca404f8e54383a1814cdb7feab451da8701

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C076, RESET $C014.

Status: **from code, not yet run.**

Pad routine: $CAED. `$14`/`$15` held/new for controller 1, `$16`/`$17` for controller 2.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

Every place that reads the buttons was followed. There is no sequence check and no hidden combination.

### Other checks

| Where | What it does |
|---|---|
| $C0EB, $C11C | Start pauses |
| $C490, $C49E | Title: Select moves the cursor, Start begins |
| $C620 | Demo: Select or Start ends it |
| $F541 | Choosing the mountain with the D-pad |

### Reset

RESET keeps the high scores if `$0780` and `$0781` hold $5A. No button check, no Reset counter.
