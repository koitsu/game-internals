# Tsuri Kichi Sanpei - Blue Marlin Hen (J)

Tsuri Kichi Sanpei - Blue Marlin Hen (Japan).nes

- MD5: f4e01182a7bffac19d684a67c31b4a4f
- SHA1: a326fd5f72219316375e44633b9548f6ba7ffd8f
- SHA256: a7d7e23dcedb02a6b739e66f1712758bd6b17e0ce099b4bc15c76a40ba557ba0

## Secrets

### Write words on the map

At the start of each day you see a map with 26 places to fish. Each place stands for one letter:

- Top row: A to F
- Middle row: G to Q
- Bottom row: R to Z

1. On the map sail to a place with the **d-pad** and press **A** to "write" its letter. Do this for each letter of the word. Do not press A while you are still in the harbour: that writes an empty letter and spoils the word.
2. When the word is done, leave the map with **Start** (this does not work in the harbour).

The words:

- **DEBUG**: there are fish at every place.
- **SPEED**: the clock in the game runs much faster.
- **YUSYO**: shows the ending for the winner.
- **ZANNEN**: shows the ending for the loser.
- **OWARI**: goes to the end of the game.

The letters are forgotten at the start of each day.

Confirmed: all five words were tried in the emulator. The letters were set by hand in memory there; writing a letter with **A** was tried for one letter.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $D0B9, RESET $C008, IRQ $D1AB.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $D5E1. Buttons in `$0228`, `$0227`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

Correction: this was the result of the script only. A secret was found later by reading the code; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: DEBUG. They can be part of an ordinary menu; no button code that leads to them was found.

### Secrets: words on the map

Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The map (bank 7 $C418, places bank 5 $BA0A) writes the number of each place chosen with A to `$04F0` (8 letters). Start leads to bank 7 $D30C and $D071, which compare it with the words at bank 4 $BA22/$BA2C. The jumps are at bank 7 $D0AF:

- OWARI: $C175. YUSYO: $C14E. ZANNEN: $C160.
- SPEED: `$03E8` = 8 instead of $B4 ($C0D7, $DAF1).
- DEBUG: `$04F8` = $FF; bank 7 $DDD0 then finds fish everywhere.

To test: watch `$04F0`, `$03E8` and `$04F8`.

Seen in MesenCE (26 December 2026): A on the place V wrote $16 (V) into the list at `$04F0`, A in the harbour wrote 0. The five words were then put into `$04F0` by hand, with the boat at V, and Start was pressed. DEBUG: `$04F8` = $FF. SPEED: `$03E8` = 8, and the clock showed 08:37 when it is normally 08:07. YUSYO: the prize giving. ZANNEN: another man on the stage. OWARI: three people on a beach at sunset. That there are fish everywhere was not checked.
