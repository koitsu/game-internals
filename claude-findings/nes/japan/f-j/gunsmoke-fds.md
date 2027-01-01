# Gun.Smoke (J) (disk)

Gun.Smoke (Japan).fds

- MD5: 5dc62496aec208b4ba66092e4af63784
- SHA1: 90ce1f4d0b5cd3c21fad79c87fa81e260b49919f
- SHA256: 6e388be9169b6400d0f3c6dcdacea6da7a46ae1bdbed1817cc32942b5ad8c283

## Secrets

### Machine gun from the start

1. On the title screen press **A, A, A, A, Select, Select, Select, Select, Right, Right, Start**. The title stays for only about four seconds, so begin at once.
2. In the first stage press **Select**. The machine gun (マシンガン) with 400 shots is in your list.

Confirmed: tried in the emulator. Without the code the list has only the normal gun.

### "It was my fault"

On the title screen press **A** once, **B** twice, **Right** 3 times, **Left** 4 times, **Up** 5 times and **Down** 6 times. You have about four seconds for these 21 presses.

Under PUSH START the words **ORE GA WARUKATTA** appear: "It was my fault." Nothing else happens.

In the American cartridge the same code changes how you aim. Here it only makes the excuse.

Confirmed: tried in the emulator.

### Go on after GAME OVER

Normally you begin again in the first town.

1. On the screen GAME OVER hold **A**, and keep it held to the end.
2. Press **B, Up, Down, Left, Right, B, Up, Down, Left, Right**.
3. With A still held, press **Start**. You begin in the stage where you lost.

Confirmed: tried in the emulator, with the third stage (COMANCHI VILLAGE) set by hand. Without the code the game began in the TOWN OF HICKSVILLE.

### Another name in the staff roll

1. Finish the game.
2. Just before the names of the staff begin, hold **A + B + Select + Start + Right** on controller 1, until the names move.
3. Under PROGRAM the name L-H-R is replaced by **KOMICHAN**.

It changes nothing in the game itself.

Confirmed: tried in the emulator. (The ending was started by hand there.)

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the controllers are read at file 0 $B8D0. `$F5` / `$F7` = new and held buttons of controller 1. Controller 2 is not used.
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

### Codes on the title and on GAME OVER

- File 1 $7DF3, title: every new press (`$F5`) is compared with two lists at once. $7F8A `80 80 80 80 20 20 20 20 01 01 10` (counter `$08`) sets `$4F`; file 0 $DF24 then gives the weapon at the start of the first stage. $7F75 `80 40 40 01 01 01 02 02 02 02 08 08 08 08 08 04 04 04 04 04 04` (counter `$07`) sends the text at $7F95 to the screen. The title waits for 255 frames.
- File 1 $9B3B, GAME OVER: while A is held (`$F7`), new presses are compared with $9BC7 `40 08 04 02 01 40 08 04 02 01` (counter `$07`). A new press that is wrong, or letting go of A, starts it again. At Start, $9BB8 clears the stage `$41` and the round `$4E` only if `$07` is not 10.
- The three codes were missing in the earlier version of this file. The [American version](../../usa/f-j/gun-smoke.md) has the first two lists. There the first one gives 300 shots, the second one changes the aim, and the third list is not in the ROM.

Seen in MesenCE (31 December 2026): first code: `$08` = 10, after Start `$4F` = 1; inventory マシンガン 400. Control run: only ノーマル. Second code: the text stood on the title. Third code: `$7A` = 1 (last life) and `$41` = 2 by hand; after the code `$07` = 10, after Start `$41` = 2 and COMANCHI VILLAGE. Control run: `$41` = 0 and TOWN OF HICKSVILLE.
