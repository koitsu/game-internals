# Fire Rock (J) (disk)

Fire Rock (Japan).fds

- MD5: dcfb6d67cf6aead29225c02337ee7c98
- SHA1: b376428412507e36e4cb8c1b98391f4a817c04a3
- SHA256: 3697e426892accdb641db3112ebf610767d077d3f03c7d97b8a641945cc57606

## Secrets

### Lives that never run out

1. Wait at the title. The words **FIRE ROCK** fall apart and come back again and again, each time in other colours, about every 5 seconds.
2. Do nothing until the words come in **plain white**. That is the 15th time, about 70 seconds after the title first appears.
3. While they are white, hold **A + B** and press **Start**. Hold all three until the game begins to load.

Nothing shows that it worked, but the number of lives (press Start in the game to see it) stays at 3, however often you are hit. It works until you switch off.

If you miss the white words, wait for them again; they come back every 80 seconds or so.

Confirmed: tried in the emulator, with the whole waiting time. The hits were made by hand.

### Give up and begin the stage again

If you are stuck, hold **Start** in the game and press **Select** before you let go of Start. Your hero dies, and you begin the stage again with all your lives back.

You can do this only a few times: three times are fine, and the fourth time the game is over. Select after you have let go of Start does nothing.

Confirmed: tried in the emulator three times in a row. For the fourth time the counter was set by hand.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: file 20 $6F55. One variable for each button: `$50` Select, `$51` Start, `$52` A, `$53` B, `$54` Up, `$56` Left, `$57` Right. Down is not read. Both controllers count, except for Select and Start.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Lives that never run out

All in file 20. The title loop begins at $602B; $6049 adds 1 to `$12` (0 to 15) each time the words come together, and `$12` also chooses their colours ($6ED2). $6130 reads the buttons until Start is pressed (`$84`), and $60DE then goes to $6210. There, only if `$12` is $0F, `$20` becomes 1 when A and B (`$52`, `$53`) are both held.

`$20` is tested in two places, $75FC and $867B: if it is not 0, the life is not taken from `$14`. It is set to 0 only at the start of the program ($6021).

Seen in MesenCE (1 January 2027): `$12` = 1 when the title appears, $0F after 14 more rounds of 295 pictures each. A + B + Start there: `$20` = 1. Controls: Start alone at $0F, and A + B + Start at $0E or 9: `$20` = 0. Then an enemy was put on the hero by hand again and again: with the code `$14` stayed 3; without it, it went from 3 to 2 and to 0, and the hero died (`$15` = 1).

### Giving up

$6B17: Start stops the game and shows lives and energy (`$14`, `$3B`). As long as Start is still held, $6B2C looks at Select: then `$15` = 1, as if the lives were gone. $6A38 takes 1 from `$13` and loads the stage again, with `$14` = 3 in the first stage.

Seen in MesenCE (1 January 2027): `$13` = 4, 3, 2 and 1 after giving up three times, `$14` = 3 again each time it was looked at. With `$13` set to 1 by hand, giving up ended the game (`$13` = 0). Start, let go, Select: nothing. The code for the lives stays on (`$20` = 1).

The other uses of the buttons are walking, jumping and the weapon ($7098 to $7220, $844C to $84EA).
