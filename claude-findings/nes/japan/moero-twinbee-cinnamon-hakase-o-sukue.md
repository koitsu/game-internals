# Moero TwinBee - Cinnamon Hakase o Sukue! (J)

Moero TwinBee - Cinnamon Hakase o Sukue! (Japan).nes

- MD5: 94953b5dd8295d3c6ef6674b809a4b02
- SHA1: 56ebe4d5f801118704c2ec9be69ea33bd0fe6324
- SHA256: 9f391160910eefaa9fb919a3868f62b08cee701e5d8ead7f25f28c2cfbe2048d

## Secrets

### Come back after GAME OVER with three players

1. Play the game for **3 players**. One player has lost the last ship, the two others are still flying.
2. The word for the end of the game stands on the screen for about 4 seconds. The player who is out holds these buttons until it goes away:
   - player 1: **A + B + Up**
   - player 2: **A + B + Left**
   - player 3: **A + B + Right**

The player comes back with 2 ships and a score of 0.

Confirmed: tried in the emulator with player 1. The moment after GAME OVER was set up by hand; with the buttons held the player came back with 2 ships, without them not. The [disk version](moero-twinbee-cinnamon-hakase-wo-sukue-fds.md) has the same code.

### Words without a use

The game contains the words STAGE SELECT, but nothing in the program shows them. They are a leftover.

On the title screen **Left** and **Right** choose between NORMAL and EASY and **Select** chooses the kind of game. These are ordinary choices.

The title screen and the words were only read in the game's code.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C000, RESET $C078, IRQ $C05E.

Status: **scanned automatically; the part below that has its own section was then read by hand; the comeback with three players was run in MesenCE.**

Pad routine: the controllers are read at bank 7 $C5FA. Buttons in `$F5`, `$07`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The comeback after GAME OVER

Bank 7 $CC63: `$56`,x counts 255 frames. Then, when at least two players have ships (`$64`), the held buttons `$F1`,x are compared with C8 C2 C1 at $CC8C (one byte for each player). If they are the same, the state `$3B`,x = 0 and $C4C7 sets the ships `$38`,x = 2 and clears the score. If not, the state becomes 6.

Test in MesenCE, three players: `$38` = 0, `$3B` = 5 and `$56` = 3 written by hand. With A + B + Up held `$38` became 2 and `$3B` 1; without it `$38` stayed 0 and `$3B` became 6.

### The words STAGE SELECT

They are text $37 at bank 0 $BC6A, right before NORMAL and EASY (text $38). Texts are drawn by bank 7 $C13F and $C15F with the number in A or X. All calls were looked at; none of them uses number $37. The number $37 at bank 6 $8ED6 is a picture number of an enemy, not a text.

Title screen: bank 7 $C655. Select changes the game type `$E8` (0 to 2), Left and Right the difficulty `$F9`, Start begins.

### Result of the script: no other secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: STAGE SELECT. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.
