# Famicom Top Management (J)

Famicom Top Management (Japan).nes

- MD5: fefa825699e0785d9f4a1c0f696ad78c
- SHA1: dd51f09682b04456275ca4d6c2623510eeaccf6a
- SHA256: 3aef9fabc966274564ed568e1d6cad772bc7e21224ce428159d42ce59de94256

## Secrets

Either controller works for all of these. "Hold" means: keep the buttons down until something happens.

### Sound test

On the title screen, hold **A + B**. A page called "サウンド テスト" (sound test) opens.

| Button | Effect |
|---|---|
| A | play once |
| B | play and repeat |
| Down | next number |
| Up | number before |
| Start | leave |

Confirmed: tried in the emulator.

### Computer companies of level 6 to 9

1. On the title screen, hold **A + B + Start**. The game goes on as usual.
2. Start a new game with 1 to 4 human players.
3. The game asks how strong the computer companies are. It now offers **6 to 9** instead of 1 to 5.

The higher the level, the better the figures with which the computer companies begin.

Confirmed: tried in the emulator up to the question. A game on these levels was not played.

### Take over a computer company

1. Wait for the end of the business year, after March. The companies have their year-end turn one after the other.
2. When it is the turn of a computer company, hold **A + B + Select + Start**. A box asks which company you want.
3. Choose a computer company with **Up** and **Down** and press **A**. Press **Left** for yes. (**B** leaves the box.)
4. The game wishes you good luck, and from now on a human plays this company.

This also works in a game with 0 human players, which otherwise plays by itself.

Confirmed: tried in the emulator, with the month set by hand to reach the end of the year sooner.

### Look into a computer company

In the same year-end turn of a computer company, hold **B + Start**. The year-end menu of that company opens, as if it were yours.

Confirmed: tried in the emulator, with the month set by hand.

For a company that is bankrupt, **A + B** does the same. Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C1A5, RESET $C000, IRQ $C87E.

Status: **read in the code; tried in MesenCE, except the bankrupt company.**

Pad routine: bank 15 `$C1E4`. Buttons in `$6E` and `$6F` (controllers 1 and 2).
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

The game is Koei bytecode. The addresses below are bytecode in bank 0, except where another bank is named. `$C9EA` in bank 15 gets the pad with system call 6 (through `$F352`) and
puts controllers 1 and 2 together with OR. All comparisons are with the whole pad, so no other button may be held.

| Place | Buttons | What happens |
|---|---|---|
| `$83A6`-`$83C7` | A + B (03) | `$6AAE` = FF00, then the sound test in bank 10 runs |
| `$83C8`-`$83D4` | A + B + Start (0B) | the title returns 1, "higher levels" |
| `$8BD7`, choice at `$8C02`-`$8C16` | | asks for the level: 6-9 if the title returned 1, else 1-5 |
| `$B5B8`-`$B5C4` | all four (0F) | `$B355`, the takeover |
| `$B5C7`-`$B5E4` | B + Start (0A) | `$AB31`, the year-end menu |
| `$B542`-`$B561` | A + B (03) | the same menu for a bankrupt company (type 10) |

Each company has 98 bytes from `$65FB`; the first word is its type, 0 = computer, 1 = human. The year-end tests are repeated 200 times for each company, so there is time to press.

### Emulator notes

- A + B on the title: the page opens; A, B, Up, Down and Start work as in the table.
- A + B + Start: the prompt is "(6-9)?", with Start alone it is "(1-5)?". Same run otherwise, 1 human player.
- Year end: month `$600D` set to 0B by hand in a game with 0 players. After the takeover `$665D` had changed from 00 to 01.
- B + Start: the menu and its texts opened.

There is no version for another region.
