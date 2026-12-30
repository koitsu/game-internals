# Sky Shark (U)

Sky Shark (USA).nes

- MD5: 57de95ec806465def894b6684a40d8fe
- SHA1: 28beae2e27019dd6ea2de2f1b02e9e49f216481a
- SHA256: 802543d743213e9b4edfec34bc19d19a42e874078da9cc24ccf1d81d52acb485

## Secrets

### 8 planes and 8 bombs

1. Press **Start** to pause.
2. Press **A, B, A, A, A, B, B, A, A, B, A, B, A, A, B, B**. When it is right, a sound plays twice.
3. The player whose turn it is has 8 planes and 8 bombs.

After a wrong button start again. You can use it again in any later pause.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 4x16K PRG, 16x8K CHR. NMI $07FD, RESET $FF00, IRQ $FF9E

Status: **from code; the pause code was run in MesenCE.**

Pad routine: bank 3 $DB64-$DB79 (and bank 0 $8526). Both controllers are combined. Each button has its own byte that keeps a short history: bit 7 is the newest reading, bit 6 the one before.
Bytes: $1B A, $1A B, $19 Select, $18 Start, $17 Up, $16 Down, $15 Left, $14 Right.

### Secret: 8 lives and 8 bombs

Pause the game with Start, then press:

**A B A A A B B A A B A B A A B B**

The sound effect plays twice when it is right. The player whose turn it is then has 8 lives and 8 bombs. A wrong button starts the code over. It can be entered again in any later pause.

How it works:

- The pause loop (bank 3 $DBCF-$DC69) calls the check at $DC6A.
- The expected buttons are the 16 bits of the two bytes $46 $53 at $DC88: 0 = A, 1 = B. $ED counts the correct presses.
- After the 16th, 8 is stored in $21,x and $23,x for the current player ($20).
- $21 is lives: set to 4 at the start ($8028) and on a continue ($817B), taken down at $8078.
- $23 is bombs: set to 3 at $DE86, checked and taken down in bank 1 ($838C, $83B8).

Seen in MesenCE: 4 planes and 3 bombs become 8 and 8, and the status line shows them after the pause.

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| $80FF, $8108 | B, A | bomb and shoot |
| $815A | Start / A | continue screen |
| $8778 | Select | 1 or 2 players on the title |
| $87A0 | Start | starts the game |
| $8BD0 | D-pad, buttons | initials for the high score |

### Reset

Not looked at in detail.
