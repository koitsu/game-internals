# Risa no Yousei Densetsu (J) (disk)

Risa no Yousei Densetsu (Japan).fds

- MD5: 965d43540c0cbd025b954885c2a9d5da
- SHA1: 45562775a083f4bc18793b8755ea1d8ca639ba4a
- SHA256: ef02149e18eb5df52852843363cee91e7e98148c0b8144b0247aa45f9ea514f5

## Secrets

### Hidden epilogue after the ending

1. Finish the game. The last page of the ending shows あなたの きーわーど (your keyword) and some letters. The game seems to be over here.
2. Wait until the page is complete and press **Left, Right, Left, Right, Down, Up**.

One more scene comes: さいかい… (meeting again). Risa and the hero meet at the beach, and she tells him that she loves him.

Confirmed: tried in the emulator. We jumped to the last page by a changed program.

### Secret name

1. On the screen where you enter your name, enter **らりされえぶ**.

The game answers with さりなばちた instead of beginning. That is たちばなりさ (Tachibana Risa, the star of the game) backwards. **B** lets you enter another name.

Confirmed: tried in the emulator. The letters were put in by hand.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **from code; tests in MesenCE are noted below.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at file 0 $DD8C. Buttons in `$F5`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Name screen code

On the screen where you enter a name press **Left, Right, Left, Right, Down, Up** (file 5 $7A2B, table $7A47 `02 01 02 01 04 08`). A wrong press starts it again. At the end $7A4D plays sound $0C, clears the screen and goes to $A626, a hidden screen. What it shows was not worked out.

### Other places with more than one button

- file 5 $7A32: `lda F5; cmp 7A47,y; bne 7A3D; inc 0418; rts; lda F5; beq 7A46; lda #00`

### Read again: no hidden screen

File 5 $79EE reads the code only while `$15` = $11, a step of the name screen (which one is open). New presses `$F5`, counter `$0418`. After six: sound $0C (`$39` = $0C) and `$D0` = $14. $A626 only clears `$A0`-`$A5` and `$CE`. So it is not a hidden screen as said above, only a sound.

To test: name screen with `$15` = $11, six buttons: `$0418` = 6, `$39` = $0C.

### Correction: not the name screen and not a sound

- The number that is compared with $11 at $79EE is `$A1`, the text on the screen. Place `$38` = 5 is the ending, room `$39` = $0B its last page. $A8E3 stores the $0C in `$39`: it is the number of a new room, not a sound. Room $0C is the epilogue (text $12).
- The file called 5 above is the ninth in the list of the disk, SUB0 on side B ($6000-$7EBF).
- The secret name is compared at $7327 with $74BB `13 14 40 16 04 4C 2F 2F 2F 2F 2F 26`; then the step `$5C` = 7 and the message is written at $6BAD.

Seen in MesenCE (26 December 2026): ending room $0B reached by hand (`$38` = 5, `$39` = $0B). When the page was complete (`$D0` = $0F) the six buttons gave `$0418` = 6, $7A4D ran, `$39` = $0C, `$A1` = $12, and the scene at the beach came. Pressed before the page was complete they did nothing. The name らりされえぶ in `$0500` and Start: `$5C` = 7 and the message; B went back to the name.
