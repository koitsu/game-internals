# Casino Kid (U)

Casino Kid (USA).nes

- MD5: 35fd18c2be933a819e4e356b0bfa4802
- SHA1: 0ffa6da8a46a07c93b054715854ff29301689a2b
- SHA256: fe5b3526861ff8b7a950498f472c6087d1a543bab8c2f33e26acc826654a9ead

## Secrets

There are four secret passwords. For each one:

1. Choose to continue with a password. Enter the words and leave **one empty place** between two words. The rest stays empty.
2. Choose **END** and, while the password is taken over and the game starts, keep the buttons of the list below held.

**How to enter a password here:** on the title choose SAVED GAME. For the empty place between two words choose **FORWARD** once. When the password is written, put the arrow on **END**, hold the buttons named below (**A** also chooses END) and keep them held for about 5 seconds, until the picture changes. If you let go too early, a normal game begins.

### A lot of money

Password **I AM A RICHMAN**, with **A + Start** held on controller 1. You have 10,000,000.

Confirmed: tried in the emulator.

### The last match at once

Password **I WANNA SEE THE KING**, with **A + Start** held on controller 1. You have 100,000,000 and go straight to the last opponent, the king.

Confirmed: tried in the emulator.

### Lose at once

Password **I WANNA GO BANKRUPT**, with **A + Start** held on controller 1. GAME OVER comes at once.

Confirmed: tried in the emulator.

### The makers' monitor

1. Enter the password **DEBUG MONITOR SWITCH ON** and go to END.
2. Hold **Start** on controller 1 and **A + Left** on controller 2. Then press **A** on controller 1 as well and keep all of them held until the casino appears.
3. When you walk in the casino, hold **A + Left** on controller 2 again. A page MONITOR opens where you can listen to the music and the sound effects.

The code also changes something in the matches. That was not tried.

Confirmed: tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $E5FA, RESET $C000, IRQ $E608.

Status: **from code, not yet run.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $E534. Buttons in `$2A`, `$2B`, `$F5`, `$F6`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Text DEBUG MONITOR SWITCH ON

Bank 5 $93C2: when the held buttons of controller 2 (`$F8`) are exactly **A + Left** ($82), the game draws the text **DEBUG MONITOR SWITCH ON** and changes the counter `$AA`. (Not drawn: it is a password, see below.) So the cartridge still has a piece of the makers' debug monitor. On which screen it counts, and what the monitor shows, was not worked out.

### Words in the program

These words were found as text: DEBUG. They can be part of an ordinary menu; see above.

### Read again in the code (26 December 2026)

**These are passwords, not texts that the game draws.** The compare list is at bank 6 $87A6, the four texts are in bank 5 at $93DF, $93FD, $941B and $9439. A password has 30 places; the bytes between the words are 0, the empty place (string of the first: `12 00 0A 16 00 0A 00 1B ...`). The check at bank 5 $936B is called once, at $87D4, right after the password is finished. The buttons are the held ones and must be exactly the ones given: `$F7` = $90 (controller 1, A + Start) or `$F8` = $82 (controller 2, A + Left).

Effects: I AM A RICHMAN sets the money `$055D`-`$0560` to 10,000,000. I WANNA SEE THE KING: 100,000,000, `$AA` = 1 and a jump through $C0F1 to bank 6 $904D. I WANNA GO BANKRUPT: jump through $C0F4 to bank 6 $8A06. DEBUG MONITOR SWITCH ON: `$AA` = 1.

`$AA` = 1: bank 5 $886D-$8887 in the casino opens the monitor ($8E63, $9457, text $9875 with MONITOR VERSION, MUSIC, SOUND EFFECT) while A + Left is held on controller 2. It is also read at bank 3 $84A8 and $8E30 and bank 4 $89D9, in the card games; there one more result of the table (value 5) is accepted. What you see of it was not followed.

The Japanese game (100 Man Dollar Kid) has the same four, as names.

Still open: which scene bank 6 $8A06 is.

To test: password screen, enter the text, END with the buttons held: `$055D`-`$0560` change (first two), `$AA` = 1 (KING, DEBUG). Then `$F8` = $82 in the casino: the monitor page.

Seen in MesenCE (26 December 2026): the passwords were typed with the controller, FORWARD for each empty place, then A + Start held for 300 frames on END. RICHMAN: `$055D`-`$055F` = 80 96 98 (10,000,000) and the casino. KING: 00 E1 F5 05 (100,000,000), `$AA` = 1 and a picture of a big house at night. BANKRUPT: GAME OVER. With the buttons held for only 20 frames a normal game began (money 50,000). DEBUG MONITOR SWITCH ON with A + Left on controller 2: `$AA` stayed 0 in four tries; the reason was not found.

Seen in MesenCE (26 December 2026): the fourth password is accepted only when A + Start is held on controller 1 as well as A + Left on controller 2: `$AA` = 1. That is why the four earlier tries failed. With A + Left kept held the page MONITOR VERSION 1.00, PRESENTED BY MIRO, SOUND EFFECT 0 opened. The change in the matches was not tried.
