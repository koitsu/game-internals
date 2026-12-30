# American Football - Touchdown Fever (J)

American Football - Touchdown Fever (Japan).nes

- MD5: 31609b871074d7e3e97a4c4ce0a8d9e9
- SHA1: 8b685f821dcdf4951493891f9ca077b78c0e336e
- SHA256: a258f7d8a90cd655b7c645f9343b6157d194b1a376ff6beb3472535feedd3463

## Secrets

### Sound test after the ending

1. Win the championship and watch the whole ending: CONGRATULATIONS, YOU ARE THE CHAMP, the players and the names of the makers.
2. When the last page has come and nothing moves any more, press on controller 1: **Up, Down, A, B, Left, Right, B, A, Select, Start**.
3. In the sound test **Up** and **Down** choose one of 17 numbers, **A** plays it, **B** stops it.

The game waits for the code as long as you like. After a mistake enter it again.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 4x8K CHR. NMI $C042, RESET $C000, IRQ $C03F.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $C0D9. `$24`, `$25`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: sound test

During the opening (wrong, see below) press **Up, Down, A, B, Left, Right, B, A, Select, Start** (bank 5 $8365, table $88CB). You get a **sound test**:
Up and Down choose one of 17 numbers, **A** plays it, **B** stops it ($839A).

### Reset

No reset trick.

### Read again in the code (26 December 2026)

Correction: the code is not read in the opening but **after the staff roll of the ending**. This is why it did nothing in the first try.

- Bank 5 $8000 is a sequence with the state `$0786` (table $8006) and the step `$0787`. It is run through $C305 from $C98E.
- State 0 ($8333): `$077E` = 0 leads to state 6. Otherwise `$077D` = 0 (the player won) leads to state 1, `$077D` = 1 to state 5. `$077E` = 2 is set at bank 6 $AE5E, after the last match.
- State 1 ($80ED) prints message 0, CONGRATULATIONS YOU ARE THE CHAMP !! (text at $8621). State 2 ($816A) shows the cast and the teams. State 3 ($8018, table $801E) prints the staff messages (`$0788` up to $34), ending with PRESENTED BY.
- Step $0A plays music $0C, step $0B is $8365, the code. There is no time limit and no other exit. Every new press (`$24`) is added to the ten places at `$078F`; the last ten must fit. Step $0C is the sound test at $839A.

To test: state 3, last page: `$0786` = 3 and `$0787` = $0B; code; `$0787` = $0C and `$078D` = 0. Up: `$078D` = 1. Quick way: when the match program is left, set `$077E` = 2 and `$077D` = 0 before $C98E, or set `$0786` = 3, `$0787` = $0B while the sequence runs.

Seen in MesenCE (26 December 2026): the last page of the ending was set by hand during a match (`$077E` = 2, `$077D` = 0, `$0786` = 3, `$0787` = $0B, `$0772` = $80, `$28` = $10), so the picture of the field stayed on the screen. The ten buttons: `$0787` = $0C, and each Up raised `$078D` (1, 2). With B instead of A as the eighth button nothing changed. The real last page and the sounds were not seen.
