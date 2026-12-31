# Parasol Henbee (J)

Parasol Henbee (Japan).nes

- MD5: c63c3c4e4ec6c03f5adf649026e57be1
- SHA1: d6bec9b16fad0ad200abf766ea9b611a15b78a9b
- SHA256: f8c928ae59b96200d5862b85ab114beb6bc8ae75e292384ab85663186c2afc5b

## Secrets

Choose **あいことば** on the title screen and enter one of these words.

### Invincible

**むてきさ** ("invincible"). The game starts at the first stage, and touching things does not hurt you.

Confirmed: tried in the emulator.

### Play the small games

- **えあわせ** ("matching pictures"): the game in which you put a face together, against the ogre.
- **すもうき** ("sumo"): the sumo fight with rock, paper, scissors, outside.
- **すもうし**: the same in the palace.

Confirmed: tried in the emulator.

### Three words that send you back

**としひこ**, **もとひろ** and **しんんん** are accepted too, but they only show またがんばって くだちゃい! ("do your best again!") and go back to the title screen. The first two are first names, perhaps of people who made the game.

Confirmed: tried in the emulator.

むてきさ was typed with the buttons. For the other words the letters were written into the memory by hand; the last step was done with the buttons.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E84C, RESET $E656, IRQ $E901.

Status: **read in the code; tried in MesenCE.**

Buttons: `$36` held, `$3C` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

- Bank 2 $BA59 compares the four letters `$042D`-`$0430` with 28 words. The pointers are at bank 2 $BCC6, each word has 4 letters and two values for `$78` (world) and `$0119` (stage).
- Most words are the normal ones that the game gives. The special ones: word 24 (25 30 10 1E) has $FF as the stage and sets `$011C` = 1; words 21-23 go to world 8, 9, 10; words 25-27 to world 11.
- `$011C` is tested at bank 3 $AFAE and bank 5 $87EE before damage is counted (`$0110`), and at $E19D.
- Letters: あ-お 00-04, な-の 05-09, る-を 0A-0E, か-こ 0F-13, は-ほ 14-18, ん 19, さ-そ 1E-22, ま-も 23-27, た-と 2D-31, や-り 32-36.

### Seen in MesenCE

Seen in MesenCE (31 December 2026): むてきさ, then the same walk through the first stage twice. With the word the energy `$0110` stayed at 5. With `$011C` set back to 0 by hand it fell to 3. The words 25-27 set `$78` to 0B; it was 0 again after the title.
