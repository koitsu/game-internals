# Gun.Smoke (J) (disk)

Gun.Smoke (Japan).fds

- MD5: 5dc62496aec208b4ba66092e4af63784
- SHA1: 90ce1f4d0b5cd3c21fad79c87fa81e260b49919f
- SHA256: 6e388be9169b6400d0f3c6dcdacea6da7a46ae1bdbed1817cc32942b5ad8c283

## Secrets

### Another name in the staff roll

1. Finish the game.
2. Just before the names of the staff begin, hold **A + B + Select + Start + Right** on controller 1, until the names move.
3. Under PROGRAM the name L-H-R is replaced by **KOMICHAN**.

It changes nothing in the game itself.

Confirmed: tried in the emulator. (The ending was started by hand there.)

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **from code; run in MesenCE.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at file 0 $B8D0. Buttons in `$F5`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Title code that changes the program

On the title screen hold **A + B + Select + Start + Right** (`$F7` = $F1): file 1 $856E writes $95 to $8C24 and $8B to $8C40. These are single numbers in data that belongs to the stages. (Not so, see below.) What is different in play was not worked out.

### Other places with more than one button

- file 1 $7E7E: `lda F5; cmp #40; bne 7E90; inc 07; ldx 07; cpx #03; bne 7E90; ldx #00`
- file 0 $C0FF: `lda F7; cmp #04; bne C107; inc 7D; lda 78; cmp #04; beq C114; inc 78`
- file 0 $C170: `lda F7; cmp #04; bne C178; inc 7D; jmp C206; dey; bne C183; lda #01`
- file 1 $856E: `lda F7; cmp #F1; bne 857E; lda #95; sta 8C24; lda #8B; sta 8C40; inc 08` (A + B + Select + Start + Right)

### Read again in the code (26 December 2026)

**It is not on the title screen.** File 1 $8531 is the staff roll of the ending. The held buttons are looked at once, at $856E, just before the roll begins; they must be exactly $F1. `$8C24` = $95 and `$8C40` = $8B are not stage data. They are bytes in the list of the lines of the roll, and they change which name line is shown under PROGRAM.

To test: start of the staff roll with the five buttons held: `$8C24` = $95, `$8C40` = $8B.

Seen in MesenCE (26 December 2026): a jump to the ending ($8488) was put at $8436, a routine that runs once just before the title. $856E ran about 2500 frames later. With the five buttons held $8576 ran, `$8C24` became $95 and KOMICHAN stood under PROGRAM. Without them `$8C24` stayed $81 and the name was L-H-R. `$8C40` is $8B in both cases.
