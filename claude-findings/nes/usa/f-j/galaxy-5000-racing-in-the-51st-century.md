# Galaxy 5000 - Racing in the 51st Century (U)

Galaxy 5000 - Racing in the 51st Century (USA).nes

- MD5: a852913c5fc5d2951f3a566632b4e0a8
- SHA1: 3930e3b329c1af5e0d6375f168b1f44d29903892
- SHA256: 061c5fe6cf39d5ee0b2df65ddb09242f698365b00f24d5b613545d8ee36a57a8

## Secrets

### Dr. Dave's cheat screen

A menu in which you choose the planet, the race and the car. It also has a sound test.

1. Wait until the title screen stands still.
2. On controller 1, press **B, Left, Up, Right, B**, one after the other, without long pauses (about 4 seconds in all).
3. Press **Start** and choose a game for **one player**. DR DAVES CHEAT SCREEN appears.
4. Change the value with the directions and go on with **Start**: first Planet, then Racenum, then Car, then Sound num. After Sound num the game starts.

If it does not work, a button was missed; try again on the title screen.

Confirmed: tried in the emulator.

### See the ending

1. Lose the game, so that **Game Over** appears without any continues left.
2. On controller 1, press **Left, Up, B, Left, Up, B**, one after the other, without long pauses.

The speeches of the ending appear. They include "BUT AS DR. DAVE SAYS... CHEATERS NEVER PROSPER...".

Confirmed: tried in the emulator. The order in which the texts appear was not worked out.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FE96, RESET $F400, IRQ $FF8F.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 7 $FE0A. Buttons in `$B6`, `$B7`, `$B8`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: the two button codes

The routine at bank 6 $97B9 compares controller 1 (`$B6`, held) with a list at (`$8F`), length `$1C`. Between two buttons no button may be wrong; A or Start ends the attempt; `$04C6` counts down from $F0. If the whole list was entered, `$04C7` = $FF.

- Title ($98FF): list $8ADF = `00 40 02 08 01 40`, length 5: B, Left, Up, Right, B. After the choice of the number of players, $95A1 tests `$04C7` and calls $9ADD. With `$98` = 0 (one player) this is the cheat screen: `$4E` planet 0 to 8, `$51` race 0 to 3, `$0517` car, `$0712` sound number 0 to $79.
- Game Over ($AA9D, only when `$0715` = 0, no continues): list $8AE5 = `00 02 08 40 02 08 40`, length 6: Left, Up, B, Left, Up, B. Then `$04C5` = $FF and $8FA3 is called, the same routine that $96E7 calls after the last race.

The texts of the ending are at $8DB3 to $8FAF.

### Result of the automatic scan: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 6 $97DE: `lda (8F),y; cmp B6; beq 97C5; ldy 04C7; jsr BE39; dec 04C6; beq 9821; jsr FDF7`

### Words in the program

These words were found as text: CHEAT. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.

Seen in MesenCE (26 December 2026): DR DAVES CHEAT SCREEN opened with Planet MERCURY, Racenum 1, Car TOMAHAWK and Sound num; `$04C7` = $FF.

Seen in MesenCE (26 December 2026): one-player game, the car stood still until the time was up (`$0715` = 0): Game Over after 6,900 frames. The six buttons: `$04C7` = $FF and the names of the makers began (Programming, Art, Additional Art, Sound and Music). The speeches of the ending were not waited for.
