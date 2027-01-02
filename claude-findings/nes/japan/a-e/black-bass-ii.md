# The Black Bass II (J)

Black Bass II, The (Japan).nes

- MD5: 96c937850b4e78d77e954c130a5f298a
- SHA1: 7b06b14d6401014f9499a49c9c2e651acbba6a56
- SHA256: 41987dc4b4cd950c4a423802e889a0058f4cd07d7c0b495de3eb24d4401e19a8

## Secrets

### Secret name MIRUN

1. Enter **MIRUN** as the name of the player. **Down** goes through the letters, **Right** goes to the next letter, **A** ends the name.

The name is accepted.

Confirmed: tried in the emulator.

### Full power throw with Start

1. Play with the name MIRUN.
2. When you throw the line, the power bar goes up and down. Normally you press **A** at the right moment. Press **Start** instead: the throw has full power at once.

Confirmed: tried in the emulator.

### See how close the line is to breaking

1. Play with the name MIRUN and hook a fish.
2. The number on the screen now shows the strain on the line, from 0.0 to 12.7. At **10.0** comes the warning sound; above 12.7 the line breaks. Holding **A** (pull in) raises it. Give line with **B**, or let go, before that.
3. The bar next to it shows how tired the fish is.

Before a fish bites, the number shows how attractive you move the lure (0.0 to 10.0).

Confirmed: tried in the emulator. The warning and the number before the bite come from reading the game's code.

### Only black bass in open water

1. Play with the name MIRUN and throw your line in open water, away from the special spots.

Every time it is a black bass that you fish for, the fish that counts. Without the name it is one of the three other kinds of fish there.

Confirmed: tried in the emulator. That this kind is the black bass was taken from the American version.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $FB88, RESET $FB32, IRQ $FB32.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 7 $F97D. `$17` = controller 1, `$18` = controller 2; `$63` chooses which one is used (two players take turns). Bank 7 $C8B6 puts the held buttons in `$0370` and the new ones in `$036F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret name: MIRUN

Enter the player name **MIRUN** (followed by a space). Bank 6 $ACEE compares the name `$0415` with the table $AD06 `4D 49 52 55 4E 20` and sets `$9C` = 1.

`$9C` is read at bank 7 $C151 (an extra number is worked out from `$0411`), $C3DF and $CB5D (a button does something there only when it is set). The American game has the same code with the name HBMAX. What the number stands for was not worked out.

Seen in MesenCE (26 December 2026): the name MIRUN is accepted (`$9C` becomes 1). What it changes while you fish was not looked at.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 6 $ACF4: "MIRUN  "

### Read again: what the name does

- **Throw** ($CB5D): the power bar `$03F1` runs up to $40 and down again. A takes the value of the moment. With `$9C` set, Start puts $40 there ($CB6A): the full power. Without the name Start does nothing.
- **Number** ($C151, only with a fish on the hook, `$040E` 2 or more): `$0411` is the strain on the line. It is added to all the time; at $C8 (200) a warning sound comes, and when it passes 255 `$040D` = 1: the line is lost. With the name, half of it is shown (`$03C7`, 0 to 127) in place of the usual number `$038A`. (Read in the American version; the Japanese one has the same code at other places.)

- **Only in this version:** $C3DA: with the name and `$030E` = 0 (probably the first lake), `$0408` is always 0. Without it, it is 1, 2 or 3 by chance ($C3F5). It chooses several tables, so it is probably the weather or the state of the fish; which was not worked out.

To test: name MIRUN (`$9C` = 1), throw with Start: `$03F1` = $40. With a fish on the hook: the number shown = `$0411` / 2.

Seen in MesenCE (26 December 2026): name MIRUN, beginner tournament, first throw: A starts the bar (`$03F1` = $13), then Start: `$03F1` = $40 and the line flew. With another name Start did nothing and the bar went on. No fish was hooked, so the number for the strain was not seen.

### Correction: the number and the kind of fish

The number is drawn as in the American version: 0.0 to 12.7. `$0408` is the **kind of fish** (0 = black bass). `$030E` is the number of the special spot under the boat ($E500), 0 = open water; it is not the first lake. There the kind is 1, 2 or 3 by chance, with the name always 0.

Seen in MesenCE (26 December 2026): a hooked fish made by hand as in the American version, A held. With `$9C` = 1 the screen showed 1.2 and then 3.6 (`$0411` = $19 and $49), without it 0.0. Throw with `$030E` = 0: `$0408` = 0 with the name ($C3EF ran), 3 without.

### The other button tests

- Bank 7 $F8FD: Start for the pause.
- Bank 7 $DF46, with a fish on the hook: A pulls ($E003), B gives line ($E0E7), the directions, and Select ($E10B). Select works once for each fish: by chance (100, 80 or 60 percent, by `$044C`) the values of the fish's pull are set to 0. We do not know if the manual tells about it. Not tried.
- Bank 7 $D461: the directions, A, and A + B together only choose a picture of the angler (`$039F`).
- Bank 6: the menus and the pages (A or Start).

Reset clears the memory and looks at no buttons. The only special name is MIRUN.
