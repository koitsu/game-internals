# Takahashi Meijin no Bouken Shima IV (J)

Takahashi Meijin no Bouken-jima IV (Japan).nes

- MD5: 041ee92c6a2a2a6956d85385e682c0d7
- SHA1: c27f5fc3ed1bd401c676532b59d4ea07c1d0dda8
- SHA256: 75207baaf86c9c13713d96e4a3bb86f0a0d16ca4bbf3cb45ff936fec4149bc16

## Secrets

### Throw the penguin and win at once

In the pushing match against the penguin on the ice block:

1. Stay on the middle part of the ice.
2. Just before the penguin touches you, roll the D-pad **Down, Down + Left, Left** without letting go.
3. Press **B** while Left is still held.

You throw the penguin over your shoulder into the water and win. The move is good for a third of a second. If the penguin has not touched you by then, do it again. Normally you have to push it off by pressing A quickly.

Confirmed: tried in the emulator, with a translated version of the game. The Japanese one has the same code.

### Leftover: TEST MODE

The game still has a menu with eight tests (sprites, graphics, sounds, scene select, demo recording, stage select, ending). No button opens it.

Confirmed: tried in the emulator, with the menu opened by hand.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $E0E1, RESET $FFAE, IRQ $E1A9.

Status: **from code; TEST MODE was run in MesenCE.** The move was run in MesenCE with a fan translation into English, not with this ROM.

Read again from the start for the Japanese ROM: the move is there, with the same code at the same addresses.

Pad routine: the controllers are read at bank 15 $E2B6. `$65` new, `$67` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: throw the penguin and win at once

**In the pushing match against the penguin on the ice block: roll the D-pad Down, Down+Left, Left, and press B while Left is still held, just before the penguin
touches you.** You throw it over your shoulder into the water and win the match. Normally you have to push it off by pressing A quickly.

- Do not let go of the D-pad between the directions; that starts the move over.
- The move is good for 20 frames, a third of a second. If the penguin has not touched you by then, do it again.
- It only works while you are on the middle part of the ice, not at its edge.

Code: bank 13 $B341-$B3A3 reads the move (step in `$05F0`) and sets `$27` to 20, which counts down. If the two touch before it is 0, `$27` becomes $D0 ($B3B9), and
the penguin (`$0611`) flies 2 pixels to the left each frame ($B275). When it is past the left edge, the match is won ($B294). The scene is number $37 (`$D2`).

Seen in MesenCE, with the translation: with the move the penguin flies over the hero and falls into the water, the hero holds up a sign, and the game goes on outside. Without it, the
penguin pushes the hero back. To get there at once, I changed the program in the emulator's memory so that the game starts in this scene.

### Leftover: TEST MODE

The game still has a menu headed **TEST MODE** (bank 5 $A802, text at $B4E4). No button opens it.

| Line | Code | What it does |
|---|---|---|
| 1 OBJ TEST | $A9C1 | look at sprites: D-pad number, A palette, B flicks through 4 variants |
| 2 CHA TEST | $AC59 | look at the graphics banks: Left, Right bank; Select changes the pattern table |
| 3 SOUND TEST | $AE37 | D-pad number, A play, B stop |
| 4 SCENE SELECT | $AF32 | D-pad number, A start there, with all items |
| 5 DEMO MAKE | $B1BE | the same, but **the game records your buttons while you play** (bank 15 $F89B, into the cartridge RAM at `$7100`) |
| 6 DEMO PLAY | $B1D4 | plays that recording back. Without one it says NOT FOUND DEMO DATA |
| 7 STAGE SELECT | $B2D4 | start at ROCK, FIRE, ICE, JEWEL, BLACK or NASU (nasu is the eggplant), with the items and hearts for it (tables at $B36C) |
| 8 ENDING TEST | $B3DC | jumps to the start of the ending (scene $EE) with all items and 8 hearts |

The menu is picked with Up, Down and A; Start leaves a test.

Seen in MesenCE, with the menu opened by a memory change (`$70` = $0C, `$71` = 0) in the Japanese ROM: the menu and its eight lines, DEMO MAKE up to playing in scene 03, the NOT FOUND message,
the six stage names, and the ending, where the hero meets his girlfriend. Playing a recording back was not tried.

Bank 6 $817C would open it from the title screen, but nothing in the ROM calls or points at it. Start on the title only goes to
$819E or $81C0, the two normal choices.

### Leftover: test functions on controller 2

Bank 1 $9E54 (at $BE54 when it runs): A on controller 2 shows the scene number and your position, B changes `$9A` through 6 values.
Nothing calls this either.

### Password

The check (bank 7 $9234) works out a checksum and what the password contains. It compares with no fixed words, so there are no special passwords.

### To test

To test: with the Japanese ROM in scene `$D2` = $37: Down, Down + Left, Left, B: `$05F0` goes 1, 2, 3 and `$27` = $14; at the touch `$27` = $D0 and the penguin `$0611` moves left.
