# Splatterhouse - Wanpaku Graffiti (J)

Splatterhouse - Wanpaku Graffiti (Japan).nes

- MD5: cb0c40716808d4173fc4a3fddbae015e
- SHA1: 2e1357ac98c78f6cdcd824bc5b4ee5d57c622689
- SHA256: 07052fa00e45ca267354df8031a9908beac6ec205bb50a6769aa1e156cd9e38b

## Secrets

### Sound and picture test

1. Hold **A, B and Down** on **controller 2**, all three together, and no other button.
2. Switch the game on or press Reset, and keep holding until the test screen appears.
3. **Up** and **Down** choose the line (CHARA or SOUND). **Left** and **Right** change the number; with A or B held it goes in steps of ten. **A** plays, **B** stops. Press Reset to leave.

Confirmed: tried in the emulator.

### Fill up your energy in the pause

1. Pause the game with **Start**.
2. Press **A and B in the same moment** on **controller 2**, with no other button held there. Your energy is filled up.
3. Press **Start** to go on.

It works three times. After that nothing happens any more. No place that gives you new tries was found in the code, except starting the console again.

Confirmed: tried in the emulator, with the energy set to 1 by hand first. Without the buttons, with A and B one after the other, or with A + B on controller 1, the energy stayed as it was.

### See the ending

1. Hold **A, Select and Up** on **controller 1**, all three together, and no other button.
2. Switch the game on or press Reset, and keep holding until the ending starts. **Start** goes back to the beginning.

Confirmed: tried in the emulator.

There is also a big test menu of the makers (with stage select), but it is switched off in the finished game.

### Not fully understood

- In a few places of the game, going to the far left and holding **Select and Right** for about a second takes you to another place. Which places these are is not known.
- At the start of one of the last stages something appears if you do not touch the controller for about 4 seconds. What it is, is not known.
- In one scene the game looks at **Up** on controller 2 and then takes other pictures. Which scene this is, is not known.

These three come from reading the code and were not tried.

## Technical details

Mapper 210, 8x16K PRG, 16x8K CHR. NMI $E0A5, RESET $E010, IRQ $E132.

Status: **read in the code; the energy, the test screen and the ending are confirmed in MesenCE.** All places that look at the buttons were read. The places under "Not fully understood" are from the code only.

Pad routine: the controllers are read at bank 7 $E1C2. `$65` / `$66` = new buttons of controller 1 / 2, `$67` / `$68` = held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Energy in the pause

Bank 5 $A43D, in the pause (`$70` = 2, `$71` = 6): `lda 0163; cmp #03; bcc; rts; lda 66; cmp #C0; bne; inc 0163; lda #10; sta 03C7`. `$66` must be exactly A + B new in one frame. `$03C7` is the energy; when the pause ends it is cut down to the normal maximum. `$0163` counts the uses; no code of its own puts it back to 0, only the clearing of the memory.

### Places with more than one button

- bank 5 $B373: `lda 0610; cmp #18; bne B386; lda 67; ora 66; cmp #21; bne B386; inc 0164` (the comparison is #21 = Select + Right; `$0610` and `$0620` are places on the screen, not buttons)
- bank 5 $B396: `lda 0610; and #F0; cmp #50; bne B3D2; lda 0620; cmp #B7; bcc B3D2; lda 67` (`$0610`: a place, not buttons)
- bank 2 $8BA5: `lda 00,x; sbc EDEE; cmp (0E),y; asl 0E0E`

### Words in the program

These words were found as text: DEBUG, SCENE SELECT, STAGE SELECT, TEST MODE. They can be part of an ordinary menu; no button code that leads to them was found.

### Secrets: buttons held at the start

The first step of the title (bank 6 $AC66) looks once at the held buttons:

- $AC6B: `$68` (controller 2) = $C4 (A+B+Down): `$70` = 9, test screen, bank 6 $B9F7. Sounds 0 to $4F.
- $AC7A: `$67` (controller 1) = $A8 (A+Select+Up): `$70` = 5, ending and staff list, bank 6 $B42C (text $A3C8).

To test: watch `$70` and `$71`.

### TEST MODE, DEBUG, SCENE SELECT, STAGE SELECT

These words belong to state 8 (bank 6 $B703, $B8D3-$B995). It needs the ROM byte $A030 to be $08, but it is $80, so the menu cannot be reached. Its cheat flags `$03A8`... stay 0.

### Three places that are not located

- Script command 13 07 (bank 5 $B33C-$B3AB): when the player is at X=$18, holding Select+Right counts `$0164` to 64 and then sets `$D0` = 5, `$D1` = $0A. It is used by an object $2C in stage 2 area 7 and an object $6D near the end of the game.
- Stage 6 area 0 (bank 5 $A2ED): if no button is pressed until `$0164` = $FE, object $1D appears.
- Object $2A (bank 5 $B32E): Up held on controller 2 puts $76 into `$07EC` (a graphics bank).

The tests of controller 2 at bank 5 $8959 belong to the display of the makers and need `$03A8`, which stays 0.

Seen in MesenCE (26 December 2026): with A + B + Down on controller 2 TEST MODE with CHARA and SOUND opened (`$70` = 9). With A + Select + Up on controller 1 `$70` = 5 and the film strip of the ending came up; it was not watched to the end.

Seen in MesenCE (31 December 2026): `$03C7` = 1 by hand in the pause. A + B on controller 2 gave `$03C7` = $10 with `$0163` = 1, 2, 3; the fourth time it stayed 1. After the pause it was 4. Control run: no buttons, controller 2 outside the pause, A then B, and controller 1 A + B: `$03C7` stayed 1 and `$0163` 0.

From the code only: while Select is held in the pause (bank 7 $EB24), the blinking mark stays off and Start does not end the pause.
