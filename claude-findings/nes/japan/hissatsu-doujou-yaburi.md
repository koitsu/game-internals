# Hissatsu Doujou Yaburi (J)

Hissatsu Doujou Yaburi (Japan).nes

- MD5: fd88cd56ed6ebdf1003af7e3471a4eab
- SHA1: 967d0c5d6b7ec0f2d694c3c700d39d13bed19929
- SHA256: 7de7b44a2a16ab7f8b9003eec8f087540235a666ef6ce523beaf0b8d8b66601e

## Secrets

### Hits do not hurt

1. After switching on wait for the story text that comes before the title screen.
2. Hold **A + B + Select + Up** on controller 1. The title screen appears at once.
3. Start the game. In normal fights hits do not take any energy from you until you press Reset.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $FEFA, RESET $FEFD, IRQ $8000.

Status: **from code; tests in MesenCE are noted below.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 15 $CE24. Buttons in `$62`, `$01`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### You cannot be hurt

On the title screen (really the story text before it) hold **A + B + Select + Up** (`$62` = $E8). Bank 14 $B219 sets `$0420` = 1 and starts the game. Bank 15 $EFB6 then no longer writes the reduced energy back to `$7E`, so **hits do not take energy away**.

Tried in MesenCE: held during the story text before the title, the code sets `$0420` to 1 and jumps to the title. The fight is described at the end.

### Other places with more than one button

- bank 14 $B219: `lda 62; cmp #E8; bne B227; lda #01; sta 0420; jmp B2F1; and #80; beq B22E` (A + B + Select + Up)

### Read again in the code (26 December 2026)

Bank 14 $B219 belongs to the story text before the title. The held buttons must be exactly $E8. `$0420` stays 1 until Reset ($C140 clears it).

Bank 15 $EFB6 is the ordinary routine for a hit; with `$0420` = 1 the energy `$7E` is not written back. Two other places ($E3B6 and $E3D5) lower `$7E` without looking at `$0420`, so some attacks or events can still hurt.

To test: story text, buttons: `$0420` = 1. In a fight let the enemy hit you: `$7E` stays the same.

Seen in MesenCE (26 December 2026): the four buttons held from power-on: `$0420` = 1. No fight was played.

Seen in MesenCE (26 December 2026): a street fight right of the dojo, twice with the same buttons, without fighting back. Without the switch the energy `$7E` went from 12 to 5 to 0 and the hero fell down. With `$0420` = 1 (written by hand, the value the code gives) the hit routine ran 6 times and `$7E` stayed at 12. The buttons themselves were tried again: `$0420` = 1, and it was still 1 much later in the game.
