# Loopz (U)

Loopz (USA).nes

- MD5: 6a25188d06ce95ff64c6dbb1778e4626
- SHA1: a5da0da41b361296f4e07d5694874ead1342ec4b
- SHA256: f390a6cbd8b8f03a9fd7de4a8b83245e01a5b4e7f5d2195e11f011aefcad423a

## Secrets

### Level passwords

| No. | Password |
|---|---|
| 1 | XPQ |
| 2 | JGS |
| 3 | ASL |
| 4 | PDS |
| 5 | WKK |
| 6 | YLY |
| 7 | RFV |
| 8 | PRC |
| 9 | NHM |

1. On the title menu go to the second line with **Down**. Press **Select** until it says GAME TYPE C.
2. Press **Start**. PLEASE ENTER A PASSWORD appears.
3. **Up** and **Down** change a letter, **Left** and **Right** move. Press **Start**.

Each password starts further on in game type C. These are the game's normal passwords. There is no special one. A wrong password starts at the beginning.

Confirmed: tried in the emulator. All nine were tried.

### Back to the title screen

1. During a game hold **A + B + Select**, and nothing else.
2. The game ends, the scores are cleared and the title comes back.

Confirmed: tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, CHR RAM. NMI $C55C, RESET $C000, IRQ $C5B4.

Status: **from code; quitting was run in MesenCE.**

Pad routine: $C63E. `$63` controller 1, `$64` controller 2 (held).
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Button combination: quit to the title screen

Hold **A + B + Select**, and nothing else, during a game. The scores are cleared and the game returns to the title screen.

The check is at $C848 and compares the whole pad byte with $E0. It runs in the game loops ($C1EB, $E8D2, $EC4E). In a
two-player game, controller 2 can do it as well. This is an ordinary "give up" control, not a cheat.

Seen in MesenCE: the title screen comes back.

### Level passwords

These are the game's own passwords, listed at $FF55 and compared at $FF05. A wrong one starts at the beginning.

| Entry | Password |
|---|---|
| 1 | XPQ |
| 2 | JGS |
| 3 | ASL |
| 4 | PDS |
| 5 | WKK |
| 6 | YLY |
| 7 | RFV |
| 8 | PRC |
| 9 | NHM |

Entry 0 is the blank password. No special word is checked besides these.

### Other checks

| Where | Buttons | What for |
|---|---|---|
| $C433, $C497 | Start | pause |
| $F19F, $F1E4 | Up, Down, Select | title menu: choose a line, change its setting |
| $FC8F to $FD20, $FEF0 | D-pad, Start | password and name entry |
| $DBB4 to $DF20 | A, B, D-pad | play |

### Reset

Nothing is kept over Reset and no button is read there.

Seen in MesenCE (26 December 2026): all nine passwords were typed with game type C (`$07FC` = 2). Each gives its number in `$07E1`, and `$07F5` = 3, 4, 4, 5, 5, 6, 6, 7, 7 and `$07EB` = 5, 10, 15 ... 45. A different starting figure comes for each. The made-up word ABC gives `$07E1` = 0, the beginning.
