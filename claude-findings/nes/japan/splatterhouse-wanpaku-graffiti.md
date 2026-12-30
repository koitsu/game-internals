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

### See the ending

1. Hold **A, Select and Up** on **controller 1**, all three together, and no other button.
2. Switch the game on or press Reset, and keep holding until the ending starts. **Start** goes back to the beginning.

Confirmed: tried in the emulator.

There is also a big test menu of the makers (with stage select), but it is switched off in the finished game.

### Not fully understood

- In a few places of the game, going to the far left and holding **Select and Right** for about a second takes you to another place. Which places these are is not known.
- At the start of one of the last stages something appears if you do not touch the controller for about 4 seconds. What it is, is not known.

## Technical details

Mapper 210, 8x16K PRG, 16x8K CHR. NMI $E0A5, RESET $E010, IRQ $E132.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $E1C2. Buttons in `$01`, `$0610`, `$00`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

Correction: this was the result of the script only. A secret was found later by reading the code; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 5 $B373: `lda 0610; cmp #18; bne B386; lda 67; ora 66; cmp #21; bne B386; inc 0164` (Start + Up)
- bank 5 $B396: `lda 0610; and #F0; cmp #50; bne B3D2; lda 0620; cmp #B7; bcc B3D2; lda 67` (B + Start)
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

### Two places that are not located

- Script command 13 07 (bank 5 $B33C-$B3AB): when the player is at X=$18, holding Select+Right counts `$0164` to 64 and then sets `$D0` = 5, `$D1` = $0A. It is used by an object $2C in stage 2 area 7 and an object $6D near the end of the game.
- Stage 6 area 0 (bank 5 $A2ED): if no button is pressed until `$0164` = $FE, object $1D appears.

Seen in MesenCE (26 December 2026): with A + B + Down on controller 2 TEST MODE with CHARA and SOUND opened (`$70` = 9). With A + Select + Up on controller 1 `$70` = 5 and the film strip of the ending came up; it was not watched to the end.

Seen in MesenCE (26 December 2026): see the note above: TEST MODE with CHARA and SOUND.
