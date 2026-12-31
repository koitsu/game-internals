# Meimon! Takonishi Ouendan - Kouha 6 Nin Shuu (J)

Meimon! Takonishi Ouendan - Kouha 6 Nin Shuu (Japan).nes

- MD5: daaa8e5be0dfaa8e9e4393c06208a874
- SHA1: 35ecf7a0c3f5ebdf9b3db6591934cfaf94d0f75c
- SHA256: 1048d7e7aae570cbfdd2c2988db055fd374f2e00db4ae0830603d395594aa0e6

## Secrets

### Your team takes no damage

1. Win the first battle. Before that the menu line パスワード (password) does nothing.
2. On the map choose パスワード in the menu at the bottom right. The screen "こんかいの パスワードは" (this time's password is) comes.
3. Wait until the whole password is written and the text ends with です。
4. Press **Up, Up, Down, Down, Left, Right, Left, Right, B, A**.

A sound plays. From now on your fighters lose no energy (PW) when they are hit. Enter it again to switch it off.

Confirmed: tried in the emulator.

### The makers' list after the ending

1. Finish the game and wait until the ending stands still (about 5 more seconds).
2. Press **Up, Up, Down, Down, Left, Right, Left, Right, B, A, B, A, A, B, A, B, Right, Left, Right, Left, Down, Down, Up, Up**.

A second, funny list of the makers rolls over the screen, with nicknames like "Hyakumangoku Hamada".

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FB03, RESET $FC95, IRQ $FBF8.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $EC05. new `$FA`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret 1: Konami code, no damage

On the title menu press **Up, Up, Down, Down, Left, Right, Left, Right, B, A** (bank 0 $8299, table $82C7). A sound plays and `$CB` changes between 0 and 1, so entering it again switches it off.
With `$CB` = 1 the routine that subtracts damage does nothing for one of the two sides ($E985). I could not tell from the code whether that side is you or the opponent.

### Secret 2: after the ending

When the ending stands still at the end, press these 24 buttons (bank 0 $B622, table $B642):

**Up, Up, Down, Down, Left, Right, Left, Right, B, A, B, A, A, B, A, B, Right, Left, Right, Left, Down, Down, Up, Up**

Then $DEBA starts another routine in bank 3. What it shows I cannot say for certain from the code.

### Read again: the screens

- **Secret 1** is not on the title menu (an earlier try there had no effect). Bank 0 $81DB shows the password and waits in the loop at $8299. It is reached from the team menu ($809A, cursor `$038F` = $0A to $0D). New presses `$FA`, a wrong one starts the code again; A at a wrong place leaves the screen. Then `$CB` changes, `$0766` = $11 and $DEF6 plays the sound.
- $E985 leaves out the damage for the side that `($20)` points to; the other side is `($28)` ($E93A). Which one is the player is still open.
- **Secret 2**: bank 0 $B622 runs after two waits of 150 frames. $DEBA goes to bank 3 $AF59: a list that scrolls, text at $B146: "KONO GEEMU WO TSUKUTTA NIICHAN TACHI" (the guys who made this game), program design, game designer, art creator, sound creator, program adviser, debug team, producer Okamoto Hiroshi, director Nishimoto Mitsunobu, PRESENTED BY ASMIK.

To test: password screen, code: `$CB` = 1. After the ending, 24 buttons: `$0765` = 1 and `$FC` (the scroll) keeps changing.

Seen in MesenCE (26 December 2026): the last part of the ending was started by hand (the first jump of bank 0 was changed to $B5DD in the emulator, then a new game). The sign for "end" (kan) stood still. After the 24 buttons `$0765` = 1, the sign rolled away and the list "kono geemu wo tsukutta niichan tachi" came with its nicknames. Without the buttons the sign stayed for 1,500 frames.

Seen in MesenCE (26 December 2026): the stage number `$0752` was set to 1 by hand so that the password line works (with 0, $80F2 only plays a sound), and back to 0 for the battle. Code after the text had ended: `$CB` = 1. In the first battle each hit of the enemy was set to 5 by hand (`$053E` at $E985). With the code Katsura stayed at 40; without it he went from 40 to 30, 20 and 5 and was beaten. The enemy lost energy also with the code on. So `($20)` is your fighter.
