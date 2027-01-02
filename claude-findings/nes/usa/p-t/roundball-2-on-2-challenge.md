# Roundball - 2-on-2 Challenge (U)

Roundball - 2-on-2 Challenge (USA).nes

- MD5: ba468562f172a28ab6bb74dd1f7e29cf
- SHA1: eb23642fd7edd4916fc61a1f9ae8c16b36f0f950
- SHA256: 570da4e543e7887cd0416e5a0d05f55b021e965d84725d60fd69bd2e6fb5c29d

## Secrets

### Passwords for the last games of the tournament

There are only 16 different places to go on, and their passwords have three characters. With these you begin in the final, **GAME 7**:

| You play | Against | Password |
|---|---|---|
| Team A | Team E | **G31** |
| Team B | Team E | **D33** |
| Team C | Team E | **639** |
| Team D | Team E | **43C** |
| Team E | Team A | **B35** |
| Team F | Team A | **837** |
| Team G | Team A | **23F** |
| Team H | Team A | **03H** |

1. In the main menu set MODE to **TOURNAMENT** and press **Start**.
2. Press **B** to continue, enter the password and choose **DONE**.

The game before the final: A **H30**, B **F32**, C **738**, D **53B** (GAME 5), E **C34**, F **936**, G **33D**, H **13G** (GAME 6).

Confirmed: 03H and 13G were tried in the emulator. The others were worked out from the code.

In the pause, **Select** turns the music on and off.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $EAB0, RESET $E005, IRQ $E73D.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 7 $FBCF. Bank 7 $FBA2 only looks for the adapter for four players.

### Buttons, read by hand

`$04B0`-`$04B3` are the buttons of the four players (held). The new presses in `$04BA` are never used. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

- Pause, bank 0 $88DD: a check for A+B. Both results go to the same place, so it does nothing.
- Pause, bank 0 $8927: Select turns the music (`$6001`) on or off. The settings are in `$6002`-`$6009`.

The other uses are the menus, waiting for a button, and the play. The program also writes into `$04B0` itself to move the players of the computer.

### The passwords

Bank 3 $84BA. The characters are kept as numbers 0 to 31 in `$66F4`, `$66F6` and `$66F8`, in the order 0123456789BCDFGHJKLMNPQRSTVWXYZ*. Two tests:

- the lowest four bits of the first number must be the opposite of those of the third,
- bits 2 and 3 of the second number must be the opposite of its bits 0 and 1, so it can be 3, 6, 9, D, M, Q, T or X.

Nothing else is tested, so each place has many passwords. The lowest four bits of the third number choose the two teams in the table at $850F (`$65E9` = yours, `$65EA` = the other). Bank 3 $87F9 shows GAME 7 if that number is odd, otherwise GAME 6 or 5. There is no special word.

Seen in MesenCE (1 January 2027): 03H: `$65E9` = 7, `$65EA` = 0, TEAM H, GAME 7. 13G: 7 and 4, GAME 6. Control 03G: refused, the page stays.
