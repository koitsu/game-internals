# Fantasy Zone (J)

Fantasy Zone (Japan) (Sunsoft).nes

- MD5: 76dba7dc0d6f61abc11f4d136bc22084
- SHA1: 578bc2d91db7c71fabaeb9624b89253ea742c64f
- SHA256: 0d74632b64868d3d95519da3087fc3307253a18cb50387f7e9de613441947936

## Secrets

### Sound test

A list of the game's music and sounds, with Opa-Opa on the screen.

1. Finish the game, so that the credits roll (the names of the people who made it).
2. While the names roll, press **Left** on controller 2 exactly **33 times**. Do not press any other button on controller 2: that sets the count back to 0.
3. Wait for the end of the names. The sound test appears.

In the sound test use controller 1: **Select** goes to the next number, **Start** plays it.

Confirmed: tried in the emulator.

## Technical details

Mapper 93, 8x16K PRG, no CHR ROM. NMI $C581, RESET $C398, IRQ $0000.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C6AE. Buttons in `$01B5`, `$04`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: sound test after the credits

The credits are at bank 3 $B8F1, called from bank 7 $DD78 after the last stage. Their text starts at $B62C (PROGRAM, ...).

- $B949: `lda $05; eor $01B8; and $05` gives the new presses of controller 2. If only Left (02) is new, `$B4` goes up by one; any other button sets `$B4` to 0.
- $B98E runs when the text has ended (`$0564` is no longer 0): `lda $B4; cmp #$21; bne`. With exactly $21 = 33 it jumps to $B731, the sound test. There is no other way to $B731.
- In the sound test `$07` is the number (0 to $0C). Select (20) raises it, Start (10) plays the sound from the table at $B8E4.

### Result of the automatic scan: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SOUND TEST. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.

Seen in MesenCE (26 December 2026): the credits were started by hand (the call at $C412 was changed to $DD6E in the emulator), so the letters were drawn with the wrong picture tiles. With 33 presses of Left on controller 2: `$B4` = $21, and after the names a screen with two lines came; two presses of Select gave `$07` = 2 and another name in the second line. With 32 presses the game went on as usual.
