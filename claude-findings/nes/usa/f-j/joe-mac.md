# Joe & Mac (U)

Joe & Mac (USA).nes

- MD5: 90540561cb17aaf84957b80fce075581
- SHA1: cfdfb8398e79162453a790150dc36c211b94b805
- SHA256: 851a79ac18458d60b85f8ed1027558875fa2cc22a2b3656959cfce73cf366b1e

## Secrets

All three are names for the high-score list. You can type a name after a game with a high score. A name has 10 characters.

### Next stage with Select

Type the name **BUNNYEAST**. The game changes it to EXCELLENT. In the next game **Select** takes you to the next stage.

Lives work as in "Lives that never run out" too.

Confirmed: the name was typed in the emulator, and in the next game Select went to the next stage, twice in a row.

### Lives that never run out

Type the name **DATABUNNY**. The game changes it to YO DUDES. In the next game you never run out of lives: each time that you lose a life, the game first sets the lives back to 4.

Confirmed: the name was typed in the emulator. In the next game the last life was lost, and the game went on.

### A name for the lazy

Leave the name empty. The game writes LAZY JOE or LAZY MAC.

LAZY JOE is confirmed: tried in the emulator. LAZY MAC comes from reading the code.

Both cheats stay until the game starts anew from the beginning (switch off or Reset).

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FD5D, RESET $FFD6, IRQ $F649.

Status: **read in the code; tried in MesenCE.**

Buttons: `$03C4`, `$03C6`. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01. Pad routine: bank 5 $89DE; A and B change places at $86EC.

### Code

- The name is typed in bank 3 (from $BB8C on it is checked); the 10 characters are at `$058C`. The words are at bank 3 $BE57 ($9E57 when it runs): LAZY JOE, LAZY MAC, DATABUNNY, YO DUDES, BUNNYEAST, EXCELLENT.
- DATABUNNY sets `$03CA` = 1, BUNNYEAST sets it to 2.
- Bank 4 $8074: when `$03CA` is not 0, `$047E` (lives) = 4 before 1 is taken off.
- Bank 7 $F37E: when `$03CA` = 2 and Select (`$03C6` and 20) is pressed, the stage ends.
- Bank 4 $A00D clears `$03CA`.

### Seen in MesenCE

`$03CA` = 2 was written by hand in stage 1: Select went to stage 2 and then further.

Seen in MesenCE (31 December 2026): with `$03CA` = 1 written by hand, losing a life with 1 left gave `$047E` = 3, twice in a row. Without it `$047E` went to 0 and the game went back to the title. `$0499` is the energy; it was set to 0 by hand to lose a life.

Seen in MesenCE (31 December 2026): the high score and the last life were set by hand (`$047B` = 9, `$047E`, `$0499`), the names were typed with the buttons. BUNNYEAST: the list showed EXCELLENT, `$03CA` = 2. DATABUNNY: YO DUDES, `$03CA` = 1, and `$047E` = 3 after the last life was lost. No name: LAZY JOE, `$03CA` = 0. The value stayed through the title screen into the next game.
