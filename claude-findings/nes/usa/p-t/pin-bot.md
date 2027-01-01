# Pin Bot (U)

Pin Bot (USA).nes

- MD5: 26ea0ff1a63a8784c8642626a56b0adb
- SHA1: 9ad07bee7b4073a4165da5559d97615e73b25faa
- SHA256: 4d471e52f0e974f331c08d305e43972e5aeadccc80946ce7b231f4a8a262e043

## Secrets

### A pause screen on controller 2

1. Plug in a second controller and start a game.
2. While you play, press **B on controller 2**. The table disappears and a screen with the word PAUSE and three pictures comes.
3. **Left** and **Right** on controller 2 choose a picture, **A** on controller 2 switches it off or on:

| Picture | What it switches |
|---|---|
| notes | the music |
| lips | the voice |
| explosion | the sound effects |

4. Press **B on controller 2** again to go on.

Controller 1 cannot open this screen and does nothing there.

Confirmed: tried in the emulator: the screen came, all three pictures could be switched off, and the game went on. What each picture does is from the code; we did not listen.

## Technical details

Mapper 119, 8x16K PRG, 8x8K CHR. NMI $FF09, RESET $FF8C, IRQ $FF38.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line.

Pad routine: the controllers are read at bank 7 $F76B, bank 7 $FF21. Buttons in `$0D`, `$0C`, `$0F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The comparison is between the score and the high score.

### The pause screen

- `$0C` and `$0D` are controller 1 (held, newly pressed), `$0E` and `$0F` controller 2.
- In play, bank 7 $C5DA: a new B on controller 2 (`$0F`, $40) jumps to $C7CD. This is bank 0 $A7CD in the ROM: it prepares the screen and sets the state `$04` = $3C. The loop of that state is bank 0 $A802.
- `$37` is the picture. A (`$0F`, $80) changes one bit of `$1C`; the table at bank 0 $A8F0 gives $01, $04, $02. Bit 0 is tested in the music (bank 3 $95B8, $9622), bit 1 in the sound effects (bank 3 $968D), bit 2 where a voice would begin (bank 7 $C868).
- B goes back to the table.

Seen in MesenCE (31 December 2026): B on controller 2: `$04` = $3C; `$1C` went 07, 06, 02, 00 with the three pictures; B again: `$04` = 0. Control runs: B on controller 1 in play leaves `$04` = 0; A, B and Start of controller 1 change nothing on the PAUSE screen.

### A leftover of the makers

Bank 0 $972E would write the position of the ball in the place of the score while Start or Select of controller 2 is held. Nothing calls it. Tried: both buttons do nothing.
