# Musashi no Bouken (J)

Musashi no Bouken (Japan).nes

- MD5: 661c3ab77d5e8445f950976c6ad6be48
- SHA1: e0cd904fa7cad0f93c9086f5c1dd4914b8a386b2
- SHA256: 191fa411d3d653a22fa04903e96a1e3e99c54af051faed123e6086bbc80ddf91

## Secrets

### Start with a very strong hero

1. Wait for the title screen.
2. Press **Select, B, A, Left, Right, B, Right, Select**. A sound plays.
3. Press **Start** and begin a new game.

After the long story at the start, Musashi is at level 45 with 255 energy, 255 magic, 205 in the other values and 65535 gold. He also carries a set of items.

The code works on the title screen only, not in the menu that follows. Reset switches it off.

Confirmed: tried in the emulator. Without the code he is at level 1 with 15 energy and no gold.

### Sound test

On the title screen press **A, B, A, B, A, B, Right, Select**. A small box with a number opens.

- **Left / Right**: music or sound effects.
- **Down / Up**: one number higher or lower.
- **A** plays it, **B** stops it.

To leave, press Reset.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $74D0, RESET $C000, IRQ $C000.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 3 $BCD3. New buttons in `$6B`, those of the time before in `$6C`. Each new button also goes into a list of the last 8 presses, `$6A1D` to `$6A24`, the latest first.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Correction: the comparison at bank 0 $BF1F is not a mark in the save RAM, as we wrote here before. It compares the last 8 presses with a list.

### The two codes

- The title loop is at bank 7 $E36B. Lists, the latest press first: bank 0 $BF30 (20 01 40 01 02 80 40 20) and $BF38 (20 01 40 80 40 80 40 80).
- Strong hero: bank 7 $E386 calls bank 0 $BF03. If the list fits, sound $1E plays and `$C9` = 1. When a new game begins, bank 7 $E3D3 looks at `$C9` and calls bank 1 $BF90, which copies 11 values from $BFAB to `$64EB` (level $2D, and so on) and 9 items from $BFB6 to `$650F`.
- Sound test: bank 7 $FE8B.

Seen in MesenCE (1 January 2027): with the code, `$64EB` = $2D, `$64EC` = $FF and `$650F` = $18 after the story, and the page with the values showed level 45. Without it `$64EB` = 1, and $E3DE never ran. The sound test was opened too.
