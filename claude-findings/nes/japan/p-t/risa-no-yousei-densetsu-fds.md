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

### Speak the spell for the frog

In the first chapter a **frog** tells you that it is under a spell. Risa asks how to break it, and the frog says that somebody must say the magic words. The hero answers that he does not know any, and the frog begs: おねがい！じゅもんを！ ("Please! The spell!").

1. Press **A** until this last sentence is on the screen, and wait until the text stops.
2. Now **make a noise into the microphone** of controller 2. Any sound will do.

White smoke comes up, and the frog turns into a pretty girl, who thanks you. The game never says that you must use the microphone. If you press A instead, the talk is over and the frog stays a frog.

Confirmed: tried in the emulator, and a control run without the noise. We did not play up to the frog: the chapter and the talk were set by hand.

### Secret name

1. On the screen where you enter your name, enter **らりされえぶ**.

The game answers with さりなばちた instead of beginning. That is たちばなりさ (Tachibana Risa, the star of the game) backwards. **B** lets you enter another name.

Confirmed: tried in the emulator. The letters were put in by hand.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line.

Pad routine: the controllers are read at file 0 $DD8C. Buttons in `$F5`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The epilogue and the secret name

- File 9 $7A2B compares new presses (`$F5`, counter `$0418`) with the table $7A47 `02 01 02 01 04 08`. $79EE calls it only while `$A1`, the number of the text on the screen, is $11. Place `$38` = 5 is the ending, room `$39` = $0B its last page. $A8E3 stores the $0C in `$39`, the number of a new room. Room $0C is the epilogue (text $12).
- File 9 is SUB0 on side B ($6000-$7EBF).
- The secret name is compared at $7327 with $74BB `13 14 40 16 04 4C 2F 2F 2F 2F 2F 26`; then the step `$5C` = 7 and the message is written at $6BAD.

Seen in MesenCE (26 December 2026): ending room $0B reached by hand (`$38` = 5, `$39` = $0B). When the page was complete (`$D0` = $0F) the six buttons gave `$0418` = 6, $7A4D ran, `$39` = $0C, `$A1` = $12, and the scene at the beach came. Pressed before the page was complete they did nothing. The name らりされえぶ in `$0500` and Start: `$5C` = 7 and the message; B went back to the name.

### The frog and the microphone

- $DD8C reads bit 2 of $4016 twice; `$F0` = 0 only if the microphone gives a 1 both times.
- File 2 $A189 runs in every frame while a finished text waits for A (`$D0` = $0F). $A1AF jumps through a table with the chapter `$38`; chapter 1 is file 10 (SUB1) $83A9.
- $83A9: if `$A1` = $97 (text at $82B7, the talk with the frog) and `$F0` = 0, `$A1` becomes $99 (text at $833D, the white smoke) and `$D0` = $0E.
- Nothing else in the code that was read uses `$F0`.

Seen in MesenCE (31 December 2026), `$38` = 1 kept by hand and `$A1` = $97 set by hand at $A771: noise at the last page: `$A1` = $99 and the text with the smoke and the girl. Noise while the text was still being written: nothing. Control run without noise: `$A1` stays $97, and A ends the talk.
