# Pachinko Grand Prix (J) (disk)

Pachinko Grand Prix (Japan).fds

- MD5: 46a0e6a29a17132f1dbdc3f181a180ba
- SHA1: 8a97d3423a50388b2727e78666e9ba9d701ba094
- SHA256: 2230b11f28b554aa4d547cccc906b0eb71366e7a8705c7027238681e11a63642

## Secrets

### The shot keeps its strength

1. Switch on and wait for the words DATA EAST CORP. PRESENTS. They come before the title picture. Hold **B + Select** there.
2. Press **A** and keep all three held. Do **not** use Start.

In the game the strength of the shot stays where you put it with Left and Right. Normally it goes down by itself.

Confirmed: tried in the emulator.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: file 1 (MAIN) $60A1. New buttons in `$29`, held ones in `$2A`. Only controller 1 is read, and one in the expansion port.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The first reading

This guess was wrong; see "Read again" below. On the title screen hold **A + B + Select** (`$2A` = $E0) and press Start or A: `$98` becomes 1. In the game file 7 $9C31 then raises `$04CA` and returns instead of doing what it normally does there. It looks like a help for the player (more balls or a longer wait); what `$04CA` counts was not proved.

### Read again: why Start does not work

An earlier try with Start had no effect: file 3 $80D7 leaves the title with a new Start or A, and the next frame the held buttons `$2A` must be **exactly** $E0. With Start held they are $F0. So the last button must be A. You can also hold all three until the title ends by itself (180 rounds).

With `$98` = 1, file 7 $B426 no longer lowers `$BD`, the strength of the shot. $9C35 also counts `$04CA`, but nothing else reads that directly. So it does not give more balls, as was guessed above.

To test: title, hold B + Select, press A: `$98` = 1. In play `$BD` stays the same without Left or Right.

Seen in MesenCE (26 December 2026): the check at $80D7 runs while DATA EAST CORP. PRESENTS is shown (frames 662 to 842), not on the title picture; there the buttons did nothing. With them held on the right screen `$98` = 1. In a training game Right was held for 60 frames: with the code `$BD` stayed at $1F for 420 frames, without it `$BD` fell from $1E to $1B.

### The other button tests

They are ordinary: the menus and the name (files 3, 7 and 8), and in the game the strength (Left and Right, file 7 $B413), B to stop shooting ($B384), Select ($B353) and Start ($B35D). No other combination is tested.
