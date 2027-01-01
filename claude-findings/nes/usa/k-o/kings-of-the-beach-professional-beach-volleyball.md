# Kings of the Beach - Professional Beach Volleyball (U)

Kings of the Beach - Professional Beach Volleyball (USA).nes

- MD5: 9e019c54864f6c4e7c4846b1a3546d25
- SHA1: f050bf9c78694332c27d7b9fdb9ef7150c30f45a
- SHA256: a38e9a8789230af6312c9299199d52c625d3167c0c29960f1f9c0d723e3c62fb

## Secrets

### Passwords for the later tournaments

| Password | You start in |
|---|---|
| **SIDEOUT** | Chicago |
| **GEKKO** | Hawaii |
| **TOPFLITE** | Rio de Janeiro |
| **SUNDEVIL** | Australia |

1. On the beach walk to **TOURNAMENT** at the right and press **A**.
2. Choose **CONTINUE** (press **Right**, then **A**).
3. Enter a password: **Right** goes through the letters, **A** goes on to the next letter.
4. Press **Start**. A wrong password starts the normal first match in San Diego.

These are the game's four normal passwords, not cheats. No secret button codes were found.

Confirmed: tried in the emulator.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $FC74, RESET $FC24, IRQ $FCC9.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line.

Pad routine: the controllers are read at bank 0 $8050. Buttons in `$00`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Four passwords

Bank 0 $BD1E compares the eight letters you entered (`$0610`) with four words at $BDC9. With the space as $D5 and A as $D6 they read:

| Word | `$CD` |
|---|---|
| SIDEOUT | 0 |
| GEKKO | 1 |
| TOPFLITE | 2 |
| SUNDEVIL | 3 |

`$CD` is the number of the tournament stage, so these are the four passwords of the game. There is no fifth word in the table. No button codes were found.

Seen in MesenCE (26 December 2026): all four words were entered with Start and accepted. `$CD` was 1 for SIDEOUT, 2 for GEKKO, 3 for TOPFLITE and 4 for SUNDEVIL (0 for AAAA), one more than the table says. The matches were in Chicago, Hawaii, Rio de Janeiro and Australia. AAAA gave San Diego, the normal first match.

The buttons are also kept in `$08` to `$0F`, read with an index. Nothing special is tested there.
