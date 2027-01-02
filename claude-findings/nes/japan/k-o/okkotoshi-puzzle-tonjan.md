# Okkotoshi Puzzle - Tonjan! (J)

Okkotoshi Puzzle - Tonjan! (Japan).nes

- MD5: 49aa431cdf8c472d0ec60fc24778c8f5
- SHA1: 3a82e4e75db9939bd01fee94de6e3684f3603a45
- SHA256: c59e6dab427224c452321b22ff2da70e5f3696c71c4295c8063de243becc178a

## Secrets

### Straight to the ending, and on to the second game

1. On the title choose the last line (この前の続き, "go on from last time") and press **Start**. The page for the password opens.
2. Choose the **7 of bamboo**: the 7th tile in the third row. Press **A**.
3. Choose the **North wind**: the 4th tile in the last row. Press **A**.
4. Go to the blue field at the end of the last row and press **A**.

The ending starts at once. Press **A** to go on in it. After it the second game begins, which has its own rounds.

Confirmed: tried in the emulator. With the 6 of bamboo instead of the 7 nothing happens.

### Choose the round

The same page takes the number of a round, 01 to 99, as two tiles. The first row has the numbers 1 to 9, and the first tile of the second row stands for 0. For round 35 enter the 3 and the 5 of the first row, then the blue field.

Confirmed: tried in the emulator with round 35. The game may tell you about these numbers itself.

### Change the music with controller 2

While you play, press on **controller 2**:

- **A**: the next of the four tunes.
- **B**: music off, and on again.

Confirmed: tried in the emulator. The same buttons on controller 1 do not change the music.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C014, RESET $C000, IRQ $C013.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 7 $C179 for controller 1 (held buttons in `$0180`) and $C198 for controller 2 (`$0188`).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01. Correction: the order was given the wrong way round here before. The bit goes through `$0189` with `ror`, but into `$0180` with `rol`.

### The password of two tiles

Bank 7 $D0AD: when two tiles are entered in the first game (bit 1 of `$041B` is 0), both are turned into digits. $D0EB compares them with $27 and $10, the 7 of bamboo and the North wind. Then the answer is 0, and $C4E8 puts $62 into the round `$040F` and goes to $E7DC, which adds 1. Round $63 is the ending ($EDB7). Any other two tiles must be digits, and the round is their number minus 1 ($D118).

After the ending $EF4B changes bit 1 of `$041B`: this is the second game. Its passwords have 8 tiles and a checksum ($D1EE).

Seen in MesenCE (1 January 2027): with the 7 of bamboo $D0F6, $C4E8 and $EDB7 ran and the ending came; with the 6 they did not. After more presses of A `$041B` went from 1 to 3 and a round of the second game was on the screen. With 3 and 5 `$040F` was $22.

### The music

Bank 7 $DB20, called in play at $DA08 and in the pause at $DBDF. B of controller 2 changes `$018C` between 0 and the number in `$018D`. A adds $11, so the numbers go $10, $11, $12, $13 and $10 again. It does nothing while the music is off or while tune $1B plays.

Seen in MesenCE (1 January 2027): with B `$018C` went from $11 to 0 and back, with A to $12, $13, $10 and so on. With A and B on controller 1 it stayed $11.

### Other uses

The rest is ordinary: the title, the tiles, Start for the pause. If you press nothing for about half a minute, the game pauses by itself (bank 7 $DA1B). Reset looks at no buttons.
