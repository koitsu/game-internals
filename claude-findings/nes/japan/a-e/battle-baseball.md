# Battle Baseball (J)

Battle Baseball (Japan).nes

- MD5: 0477b677111181da841fd16424745f22
- SHA1: f914daafb1a61a5a3a9779d4ccbf67015fec23d1
- SHA256: 05eb07849254b8d9520d2455c97b23af779d93190a647be727b01c89f89931cb

## Secrets

### Sound test

1. On the title screen hold **A + B + Start + Up**.
2. The SOUND TEST opens, with numbers for the music (BGM) and the sound effects (SE).

Confirmed: tried in the emulator.

### Win the league after one day

1. Choose リーグ戦 (the league) and begin a new one with はじめる. Play the games of the day. (With COM against COM and みない, "don't watch", a game is over at once.)
2. After the last game of the day the BANPRESTO-NEWS come. Press **A** until the announcer says いじょうのような けっかとなりました ("those were the results").
3. Hold **A + B** on **controller 2**, and nothing else there.
4. The announcer goes on: the winner of the league is ... your team! Press **A** on controller 1.

Then three heroes on a black screen stop you: whoever wants to be the winner must beat them first. The next game is the final against the ヒーロー オールスターズ (Hero All Stars).

Confirmed: tried in the emulator up to the page before the final. Without the buttons the league went on with its next day. The final itself was not played.

### A team against itself

In an open game (オープン戦) the second player cannot choose the team of the first one: the arrow jumps over it.

1. Choose the first team as usual.
2. For the second team hold **Select + Start** on controller 1. Now the arrow also stops on the first team. (In a game for two, controller 2 moves the arrow.)
3. Press **A** there. Both teams are the same.

Confirmed: tried in the emulator in a 1P GAME. Without the two buttons the arrow never stopped there.

### All-Star players without colour

1. Choose オールスター and pick the players of both teams.
2. When you confirm the last question, hold **Select** on controller 1 until the next page comes.

In the match the red of the figures is gone; the heroes are grey and white, as in an old film.

Confirmed: tried in the emulator. Without Select they were red and white.

## Technical details

Mapper 4, 32x16K PRG, no CHR ROM. NMI $C9DB, RESET $FEC1, IRQ $FEC0.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the controllers are read at bank 31 $CB1F. `$24` / `$25` = held buttons of controller 1 / 2, `$2A` / `$2B` = new.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Hidden menu

Hold **A + B + Start + Up** ($D8) when the game starts: bank 31 or the last bank goes to $C0EB, a hidden menu. **A + B on controller 2** copies values there. What the menu contains was not worked out.

Seen in MesenCE (26 December 2026): it is a **SOUND TEST** with BGM and SE numbers. Hold the four buttons on the title screen.

### Other places with more than one button

- bank 31 $C0CE: `lda 24; cmp #D8; bne C0EB; lda #18; ldy #80; jsr C974; jsr C97D; lda 2A` (A + B + Start + Up)

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 25 $84C3: "MINATO"

### Select on the team pages

- Bank 26 $B1E7 and $B205: when `$24` has Select and Start, the number of the other team, which the arrow must jump over, is replaced by $FF.
- Bank 25 $A5FF, end of the All-Star choice: Select held (`$24` AND $20) raises `$607F`. Bank 31 $C9B9 then puts 0 into the colours `$0112`, `$0116`, `$011A` and `$011E` whenever the colours of the match are loaded.
- Bank 29 $9166, last page of the news (`$6036` = 13, only in the league: `$6039` = 0): `$25` exactly $C0 (A + B on controller 2) copies your team `$6400` to the champion `$6417` and sets `$6422`, `$6423` and `$6424` to 1. Without it the game wants to see `$6410` = 69 and `$6411` = 8, the end of the season. Bank 31 $C64E goes on with the final. An earlier version of this file put this check into the sound test. That was wrong.

Seen in MesenCE (31 December 2026): オープン戦, 1P GAME, first team ULTRA'S (`$08` = 0): the second arrow stayed at `$09` = 1 when Left was pressed; with Select + Start held it went to 0. After A the line-ups were US and US. All-Star: Select held at the end: `$607F` = 1, `$0112` = 0 and a grey pitcher; without it `$607F` = 0, `$0112` = $21 and a red one. League, all four games of the first day COM against COM: on the last page of the news A + B on controller 2: $91A5 ran, `$6422` to `$6424` = 1, then リーグゆうしょうは, the three heroes, and the final ULTRA against ヒーロー オールスターズ. Control run: the three stayed 0, and after the news the next day began.
