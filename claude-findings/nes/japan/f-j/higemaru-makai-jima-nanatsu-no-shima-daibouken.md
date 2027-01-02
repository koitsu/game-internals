# Higemaru - Makai-jima - Nanatsu no Shima Daibouken (J)

Higemaru - Makai-jima - Nanatsu no Shima Daibouken (Japan).nes

- MD5: a1233b8a1fdb8be3a3a8a8617fe720f8
- SHA1: 0b48dbdfd8fc93de71f3abf2664ad675ddf51762
- SHA256: c52aa475af9a6370dd7652e6d0df82d7904bef5ffa09d010e83cdeb2b445e8c1

## Secrets

### Nobody can hurt you, and walls do not stop you

1. On the title (GAME / PASS WORD), leave the arrow at GAME.
2. Hold **B** and press **Start**.

Now hits do nothing to you, and on land you can walk through things and even out of the map. The price: land, houses and ships are drawn with the wrong pieces, so it is hard to see where you are. Your ship still stops at the coast. It lasts until you start a new game without B.

This looks like a test mode of the makers. Confirmed in the emulator; the hits were made by hand.

### Start without losing your things

Hold **Up** and press **Start** on the title. The game then does not clear the part of its memory where it keeps what you have done. So after a game over this should let you go on with your things. After switching on it makes no difference.

This comes from the code. In the emulator we only saw that the memory is kept, with values written by hand; it was not tried after a real game over.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C0CF, RESET $C081, IRQ $C11F.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 7 $C390. `$47` and `$48` = controllers 1 and 2, held. New buttons in `$54` and `$04F5`; `$7E` is a copy of `$47` for the game.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The title

Bank 7 $C605 waits for a new Start or Select. With the arrow at GAME, $C68E then compares the held buttons `$47`:

- $18 (Up + Start): goes to $C6B5, which clears only `$B0` to `$EF`. `$5F`, `$0670` to `$0677` and `$0480` to `$04BF` stay as they are.
- $50 (B + Start): `$5F` = $82, and the three areas are cleared.
- $D0 (A + B + Start): is compared too, but does the same as everything else. Perhaps another mode was taken out.
- Anything else: `$5F` = 0, and the three areas are cleared.

### What `$5F` does

- Bit 7: bank 6 $A852 skips the part that handles a hit (`$70` bit 0). $B1B2, $B1ED and $B2F3 do not put you back to the old place when something is in the way.
- Bit 1: bank 7 $DCFA takes other numbers for the pieces of the background ($A0 instead of $80).
- Bit 6 is tested at $C7B3, $C805 and $C830, but nothing sets it.

Seen in MesenCE (1 January 2027): B + Start gave `$5F` = $82, Start alone 0. With both the game was brought to a ship by hand (`$70` = 1). There a hit made by hand (`$70` = 1, `$92` = 1) started the time after a hit in the normal game (`$A4` = $4E) and did nothing with the code (`$A4` = 0). With the code the hero walked out of the room; without it, the barrels and walls stopped him. At sea the coast stopped the ship in both. Up + Start kept values written by hand to `$0670`, `$0674`, `$0480`, `$0490` and `$5F`; Start alone cleared them.

The other uses of the buttons are ordinary: sailing, walking, lifting and throwing, Start for the pause.
