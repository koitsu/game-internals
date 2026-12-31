# Lemmings (U)

Lemmings (USA).nes

- MD5: 38ffd69829c63306fd7c3fb82a9484cf
- SHA1: 06d7b536f4215e9649025cea04941d78f4f8956a
- SHA256: fdb160cc3bb4e860b41e7bbbf88f6e872e366968128f7fc5598850fe5989c05f

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

The passwords are only those of the 100 levels. There are no special ones.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $0100, RESET $FEA0.

Status: **from code, not yet run.**

Pad routine: $C6CF (a copy at bank 6 $A3A2), controller 1 only. `$52` held, `$D9` the previous value.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

### Passwords

Six letters. The game compares them with a plain list, 4 difficulty levels x 25 levels ($EB89 to $EBCD). The list has nothing
except the 100 levels.

### Other checks

| Where | Buttons | What it does |
|---|---|---|
| $C173 | Up, Down, A, B, Select, Start | main menu |
| $E414 | Start | pause |
| $E428, $E4C0 | B with Left / Right | choose a skill |
| $E43A | D-pad, A | move the cursor, use it |
| $EB00 | D-pad, Start | password entry |
| $E86D | A, B | go on after a level |

### Reset

No button check and no Reset counter.
