# Xevious - The Avenger (U)

Xevious - The Avenger (USA).nes

- MD5: 018528396222bd6ab9d3ef35ecd6ca6d
- SHA1: f2d2b32dc2d37db045ff3bf52a7318827e01a505
- SHA256: 46941d63cbe5d7038050f54d8527ce90f09e702effdc6f41d95dc9496930c749

## Secrets

No secret button code that works was found.

A long code on controller 2 is still in the game, but it does nothing; this was tried in the emulator. The developers' invincibility is in the game too, but no button switches it on.

## Technical details

Mapper 0 (NROM), 32K PRG at `$8000-$FFFF`, 8K CHR-ROM. (In `work/xevious`, bank 0 = `$8000`, bank 1 = `$C000`.)
Status: **from code; the controller 2 code and the invincibility were run in MesenCE.** Joypad/Reset secrets only.

Result: **no working secret found.** The ROM does contain a complete 22-press code detector on
controller 2, but the routine it calls is empty, so entering the code does nothing.

Buttons (`$FE37`, bits shifted in with `ROR`, so the order is the reverse of the usual one):
A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.
`$06` / `$0A` = held, P1 / P2. `$09` / `$0D` = newly pressed, P1 / P2 (debounced: pressed for
2 frames after 2 frames released). Everything runs in the NMI, one sample per frame.

Normal controls: D-pad moves, A bombs, B fires. On the title, Select switches 1/2 players and
Start begins. Start on controller 1 pauses. In a 2-player game player 2 uses controller 2 (`$F650`).

### 1. Controller 2 code on the title screen: detected, but has no effect

On **controller 2**, hold **A or B** (or both) and press:

    Right x9, Up x2, Left x2, Down x9

| Address | Role |
|---|---|
| `$FC9B-$FCC7` | matcher, once per frame, only while `$10` = 0 (title scroll and title) |
| `$FF06-$FF1C` | table `80 80 80 80 80 80 80 80 80 10 10 40 40 20 20 20 20 20 20 20 20 20 00` |
| `$ED` | presses matched (0-22) |
| `$E8` | next button expected; becomes 0 when the code is complete |
| `$FD96-$FD9A` | every frame: if `$E8` = 0, `JSR $C00F` |
| `$C00F` | `60`, a bare `RTS` |

- **Effect: none.** `$FD96` is the only place that reads `$E8`, and only the matcher reads `$ED`.
  Once complete, the empty routine is called every frame until Reset or power-off.
- Seen in MesenCE: all 22 presses are counted (`$ED` = 22, `$E8` = 0). The game that follows was the same as one without the code for the
  4200 frames (70 seconds) compared.
- Probably a feature removed before release. Nothing in the ROM says what it was.
- A wrong press sets `$ED` back to 0. That press is not counted as the first of a new try, and
  there is no lockout. Two buttons newly pressed on the same frame count as wrong.
- Pressing A or B after starting is also a wrong press, so hold it first and keep it held.
  With neither held, input is ignored and progress is kept.
- The demo does not clear progress; it only stops the matcher running.

### 2. Reset: keeps scores, no trick

- `$FB05-$FB25` copies scores and a few settings to page 1 before RAM is cleared. If `$0100-$0108`
  holds `4B 65 69 20 43 72 6F 73 73` ("Kei Cross", `$FC45`), `$FBA1-$FBC2` copies them back.
- So Reset keeps the high score (`$4B`), both players' scores (`$80`, `$9A`) and the 1/2-player
  score display (`$5E`). Resets are not counted: `$5E` is incremented at `$FB92`, but on a warm
  reset the saved value then overwrites it.

### 3. Built-in options that cannot be reached

`$63` acts like a set of DIP switches, decoded at `$FBCF-$FC0B`. It is always 0: the RAM clear zeroes
it, and the only store restores its own saved value (`$FBBD`).

- bit 7: **invincibility**. It makes `$EE` 0, and `$F644` then cancels the player's death.
- bits 4-6: bonus-life score settings; bits 2-3: difficulty values `$40`/`$66`
- bits 0-1: lives, table `03 01 02 05` at `$FC21` (3 is used)

No button input changes it. It could only be used by changing memory or the ROM. It is read only at start-up, but Reset keeps it: set
`$63`, then press Reset.

Seen in MesenCE, with `$63` = $80 set by hand and then Reset: the ship is hit but never lost in 70 seconds of play without moving. The normal game loses
ships in the same time and is down to "0 SOLVALOU LEFT".

### 4. What else was checked

- All pad reads: title scroll (`$A53A`, Select/Start skips it), title (`$A57A`, `$A585`), demo
  (`$FCCE`, Select/Start returns to the title), pause (`$FCEA`, Start), gameplay (`$F657`), and the
  matcher above.
- Pause checks nothing except Start. Game over checks nothing. No continue, stage select or sound
  test found.
- Outside the matcher, controller 2 is used only for player 2's turn.
- Hidden text at `$FF1E`, visible only in a ROM dump: copyright and staff credits (MAIN: KEI CROSS,
  and others). No code reference to it was found.
- A code trace from the vectors, through all the dispatch tables found, covered the code. The
  remaining gaps were listed and look like data, but were not all decoded byte by byte.

Not covered: gameplay secrets (hidden objects, bonuses), and the sound driver and enemy code beyond
confirming that they do not read the pads.
