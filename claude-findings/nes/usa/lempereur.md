# L'Empereur (USA)

Empereur, L' (USA).nes

- MD5: 13bc9e09e4e4d9a2d62217fe56735410
- SHA1: 87692a79a9a57074f8b7734f79e62dbda7cc8b09
- SHA256: 4a08faf6db996c4235add5b7db3024c7757514377b0c52ed5a55a557c670e458

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 5, 16x16K PRG, 16x8K CHR. NMI $F64C, RESET $F500.

Status: **from code, not yet run.**

Pad routine: $F9F8. `$9C`/`$9D` held.
A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Like the other Koei games, most of the program is bytecode, run by a small interpreter. System call 16 ($FCF4) gives the bytecode the
pad. All reads go through one function, $C65F, apart from six in bank 8 that only look for Start.

### Result: no secret codes found

I read every caller of $C65F. Each one compares the pad with single buttons, never with a combination or a sequence.

### Other checks

| Where | Buttons | What it does |
|---|---|---|
| Bank 8, six places | Start | skip the opening and other scenes |
| $CB8D | Select | leave the number entry with a special answer that the menus use |
| $C8D0, $CA38 and other menus | D-pad, A, B | choose, accept, cancel |

If controller 1 is not pressed, the game takes controller 2 on the screens that belong to no player.

### Reset

The RAM is cleared. No button check and no Reset counter.
