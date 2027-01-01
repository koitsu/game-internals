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

- **DEBUG**: each of the places A to P has its own kind of fish: 16 kinds at 16 places. There are no fish at Q to Z.
- **SPEED**: the clock in the game runs much faster.
- **YUSYO**: shows the ending for the winner.
- **ZANNEN**: shows the ending for the loser.
- **OWARI**: goes to the end of the game.

The letters are forgotten at the start of each day.

Confirmed: all five words were tried in the emulator. The letters were set by hand in memory there; writing a letter with **A** was tried for one letter.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $D0B9, RESET $C008, IRQ $D1AB.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line.

Pad routine: the controllers are read at bank 7 $D5E1. Buttons in `$0228`, `$0227`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secrets: words on the map

Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The map (bank 7 $C418, places bank 5 $BA0A) writes the number of each place chosen with A to `$04F0` (8 letters). Start leads to bank 7 $D30C and $D071, which compare it with the words at bank 4 $BA22/$BA2C. The jumps are at bank 7 $D0AF:

- OWARI: $C175. YUSYO: $C14E. ZANNEN: $C160.
- SPEED: `$03E8` = 8 instead of $B4 ($C0D7, $DAF1).
- DEBUG: `$04F8` = $FF; bank 7 $DDD0 then fills the table of the fish.

To test: watch `$04F0`, `$03E8` and `$04F8`.

Seen in MesenCE (26 December 2026): A on the place V wrote $16 (V) into the list at `$04F0`, A in the harbour wrote 0. The five words were then put into `$04F0` by hand, with the boat at V, and Start was pressed. DEBUG: `$04F8` = $FF. SPEED: `$03E8` = 8, and the clock showed 08:37 when it is normally 08:07. YUSYO: the prize giving. ZANNEN: another man on the stage. OWARI: three people on a beach at sunset.

### The fish of DEBUG

- The table `$030A`-`$03D9` has eight fields for each of the 26 places (`$0288`, A = 1). A field that is not 0 is a kind of fish ($F0FA, $DFBF).
- Normally the table is filled from a list for the day. $DDD0 writes 1 into all fields of A, 2 into those of B, and so on up to 16 for P. The rest stays 0.
- Correction: an earlier version of this file said that there are fish at every place.
- New presses of controller 1 are in `$0224`, and all tests of it in bank 7 want one button. Controller 2 would be used only with `$0223`, which is always 0.

Seen in MesenCE (31 December 2026), word set by hand: the first field of the 26 places is 1 to 16 and then ten times 0. Control run without the word: different kinds at 18 of the places, among them S, T and X, and 0 at the others.
