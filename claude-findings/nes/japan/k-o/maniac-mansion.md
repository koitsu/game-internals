# Maniac Mansion (J)

Maniac Mansion (Japan).nes

- MD5: 5835600abb0a8de98d905da545350160
- SHA1: d5e63df09043f4bdd810cfe1eb99bf3b368826bf
- SHA256: 7cba1e7d265e8c9e7dadfe51f0ee331bb9c2c48e4f50a86a30aa575fbba9ca98

## Secrets

### Sound test

1. On the screen with the seven children move the cross to **PASSWORD** (top left) and press **A**.
2. Enter **よいおとききたいなあ** (yo i o to ki ki ta i na a, "I want to hear good sounds") and nothing else. Then choose **おわり** (end).
3. The screen MANIAC MANSION SOUND TEST MODE appears.

In the sound test: **Right** and **Left** change the number by 1, **Up** and **Down** by 16. **A** plays it, **B** stops it, **Start** restarts the game.

Confirmed: tried in the emulator.

## Technical details

Mapper 2, 16x16K PRG, no CHR ROM. NMI $F000, RESET $FF01, IRQ $FF00.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 15 $F138. Buttons in `$F1`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: sound test

Bank 7 $8DC1 compares the entered password (from `$0551`) with the list at bank 7 $9B92 = `25 01 04 13 06 06 0F 01 14 00`, end mark `47`. With the kana in their normal order (00 = a, 01 = i, 04 = o, 06 = ki, 0F = ta, 13 = to, 14 = na, 25 = yo) this is the sentence above. If it matches, bank 7 $9960 starts bank 10 $A000, the sound test. The number is in `$30` (0 to $0D).

The same place knows other special passwords. They were not worked out:

- $9B71 (7 signs): message at $98F5.
- $9B78 (4 signs): message at $991B.
- $9B7C (6 signs): $996F, restart.
- $9B82 = `0D 0F 05 23 07 25 02 05`: message at $9932.
- $9B8B = `37 2E 39 32 30 3C`: message at $9949.
- An empty password starts the game ($990C).

### Result of the automatic scan: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SOUND TEST, TEST MODE. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.

Seen in MesenCE (26 December 2026): よいおとききたいなあ was typed with the controller, and おわり opened MANIAC MANSION SOUND TEST MODE, SELECT NUMBER 0. The other special passwords were not tried.
