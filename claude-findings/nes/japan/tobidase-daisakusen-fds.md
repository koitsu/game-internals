# Tobidase Daisakusen (J) (disk)

Tobidase Daisakusen (Japan).fds

- MD5: f474926a59904b900fa415d6c5dd8947
- SHA1: 26ceb781c4df69ed22f60f844bb0806fbeed30a3
- SHA256: f522938722b7e9e5d0e223f4c6218d32f0f508856b73ade87304bfdf9bec538e

## Secrets

### Double speed

1. Start the disk and turn it over when the game asks for it. Wait for the title where the hero runs on the squares.
2. Press **B** four times.
3. Hold **Up + Left** and press **Start**.

Everything comes towards you twice as fast. It works on the same screen after GAME OVER too.

Confirmed: tried in the emulator on the title; after GAME OVER it is from the code.

### Continue after GAME OVER

1. After GAME OVER wait for the title.
2. Hold **A** and press **Start**.

You go on in the same world. With Start alone you begin again at world 1.

Confirmed: tried in the emulator. (The world was set by hand there.)

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **from code; both codes were run in MesenCE.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at file 1 $63B2, file 4 $8A61. Buttons in `$25`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### First reading of $8A01 (wrong, see the end)

After a game over (`$28` = 4) hold **Up + Left**: file 4 $8A01 sets `$E4` to 2 and starts again at $8015; without the buttons `$E4` gets another value. It looks like a continue, but what the 2 stands for was not proved.

### Other places with more than one button

- file 4 $8A01: `lda 25; and #0A; cmp #0A; bne 8A0B; ldx #02; stx E4; jmp 8015; rts` (Up + Left)

### Read again: the continue is A + Start

File 4 $89DE: `$E2` other than 0 means game over, `$29` other than 0 means Start was pressed. Then `$25` is looked at once: with A held `$E2` = 0 and `$EE` stays; without A `$EE` = 0 as well. `$EE` is the number of the world (0 to 7; $8041 goes to the ending at 8). So the continue is **A**, not Up + Left as the section above says.

Up + Left also needs `$28` = 4. `$28` goes up by 1 with each press of B ($8ACA; cleared at $9129 when the game is over). It makes `$E4` 2 instead of 1.

To test: lose in world 2 or later, GAME OVER, hold A, press Start: `$EE` keeps its value (1 or more), `$E2` = 0.

### What `$E4` does (26 December 2026)

$89C4 to $8A0D is the same routine as in 3-D WorldRunner (bank 6 $88D4). $A2F1 copies `$E4` to `$70`, and `$70` is added to the distance of every object ($A7EB and about 25 other places). So 2 is double speed. `$E2` is set at power-on ($800E) as well as after a game over ($9123), so both codes work on the first title too. `$28` counts the presses of B and must be exactly 4.

Seen in MesenCE: BBBB, then Up + Left + Start: `$E4` = 2 and `$70` = 2 in play; Start alone: both 1. With `$EE` = 3 set by hand on the title, A + Start began at WORLD 4-1, Start alone at WORLD 1-1. Side B was put in at $629F.
