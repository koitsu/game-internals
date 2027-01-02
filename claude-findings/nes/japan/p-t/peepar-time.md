# Peepar Time (J)

Peepar Time (Japan).nes

- MD5: 9e3fae30370ad0c93d9613393fceb17e
- SHA1: 37f4be04d885c4483ba202d73306ac5c2dcc3498
- SHA256: 4b340e02d00016f80d8da6b101fd4dd87c8caf3f52caa184fce8e902c3326e08

## Secrets

No hidden code was found.

### Passwords for later stages

Choose **1 PLAY** or **2 PLAY**, then **PASS WORD** with Select, and press **Start**. Up and Down change a number, Right and Left go to another place, and Start ends it. The game shows these passwords itself while you play, so they are not hidden. There are only nine:

| Password | Starts at stage |
|---|---|
| 912345 | 6 |
| 226783 | 11 |
| 585476 | 16 |
| 832164 | 21 |
| 141092 | 26 |
| 303628 | 31 |
| 499531 | 36 |
| 658951 | 41 |
| 777039 | 46 |

Confirmed: all nine were tried in the emulator with 1 PLAY. A wrong one leads back to the title.

## Technical details

Mapper 3, 2x16K PRG, 2x8K CHR. NMI $8082, RESET $8000, IRQ $8081.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 0 $98FC. Held buttons in `$07` and `$08`, new ones in `$09` and `$0A`, repeated ones in `$0B` and `$0C`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Correction: `$62` and `$E5` are not buttons, as we wrote here before. They keep the direction of a figure.

### The passwords

Bank 1 $F45F compares the six numbers at `$062F` with the list at $F765 (pointers at $F74A). The place in the list gives the stage from $F75C (5, 10, ... 45) in `$2B`, which bank 0 $8224 copies to `$7E`. The stage on the screen is one higher. The texts that show the passwords are at bank 0 $9368.

Seen in MesenCE (1 January 2027): `$7E` had the right value after each of the nine; with 777038 it was 0 and the title came back.

### Other uses

Start for the pause (bank 0 $8503), A to go on, and the play (bank 1 $CBBC), where the buttons come from the controller of the player whose turn it is. No combination of buttons is tested, and Reset looks at none.
