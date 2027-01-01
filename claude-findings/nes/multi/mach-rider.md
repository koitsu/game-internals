# Mach Rider (Japan, USA)

Mach Rider (Japan, USA) (En) (Rev 1).nes

- MD5: aefefec8c936c101f54ab65a898d53d4
- SHA1: 169494288b0424902ec29503229a828a8071e414
- SHA256: 7b7730399634179095479830a3dc1b46ef4af3865db650577d2006c2cc0cc789

Mach Rider (Japan, USA) (En).nes

- MD5: 3634d67bd54c9ef3eb156e4ad2aefdad
- SHA1: 8b9adc43a8143cfe91d757d5d23d75ffb83d97ff
- SHA256: 3fff29a6d9d63f4a9ecd23820d2e250818e1070f67a9ad692433a32ed93151c3

## Secrets

### Wipe the whole course in DESIGN

1. Open DESIGN and draw something.
2. Hold **A + B** and press **Start**.
3. The whole course is empty again, at once and without a question. There is no way back.

Start alone, or A + B alone, does not do this. The manual may explain it, we do not have it.

Confirmed: tried in the emulator with both versions of the game.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $8070, RESET $8000, IRQ $8147.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line.

Pad routine: the controllers are read at bank 0 $80A3, bank 0 $ABCB. Each button has its own variable: A `$54`, B `$55`, Select `$51`, Start `$52`; `$57` is 1 for Up and 0 for Down, `$58` is 1 for Left and 0 for Right, $FF means not pressed.

The odd input is the cassette recorder, which saves the tracks that you design. The comparison with a word is a check of the RAM and the high score.

### DESIGN

Bank 0 $9CEA: `$54` (A), `$55` (B) and `$52` (Start) together: $9CFE fills the course at `$0700`-`$077F` with the empty piece $21 and builds the screen again ($9C59). Both versions have the same code at the same address.

Seen in MesenCE (31 December 2026): Rev 1, pieces placed. A + B held: no change. Start alone: no change. A + B held, then Start: the field is empty and `$0700`-`$077F` is $21 everywhere. First version: one piece placed, A + B + Start emptied the field; the two controls were not repeated there.

The title and the menus test only Select, Start and the directions. A or B makes the text of the story appear faster (`$5B`, $D0F3).
