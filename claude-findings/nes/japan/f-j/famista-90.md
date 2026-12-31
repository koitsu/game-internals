# Famista '90 (J)

Famista '90 (Japan).nes

- MD5: 547dfa418485e6f368f90ebe77950b79
- SHA1: ba6d69cd65b3228a2a3d3005b9949f1a78f878d5
- SHA256: 8c96643ef7f8cb39c0d01e4cfcaf50fac58365ba856d56d3d28c08fa0f64845a

## Secrets

### Test mode

A menu left by the makers: TEST MODE, with STADIUM, CHRGEN (pictures), SOUND, TEAM DATA, STAFF and MONITOR.

1. Wait for the title screen.
2. On controller 1, hold **A + B**.
3. Keep holding and press **Start**.

In the menu: **Up** and **Down** choose a line, **Left** and **Right** change its value, **A** opens it or plays the sound. **Start** leaves the menu.

Confirmed: tried in the emulator.

## Technical details

Mapper 19, 8x16K PRG, 16x8K CHR. NMI $FAE2, RESET $FA60, IRQ $FA60.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 7 $EAC9, bank 7 $EB54. Buttons in `$0B`, `$0127`, `$012A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: test mode

The game is run by the state number `$21` (table at bank 7 $E667). State 5 is the title ($E704). When Start is pressed, $E715 does `lda $09; and #$C0; cmp #$C0`: with A and B held on controller 1 (`$09`) the next state is $0A, otherwise $1B, the normal game.

State $0A ($E7D9) sets `$22` = 0, and state $0B ($E7DF) runs the menu, the program at the start of bank 4 (shown at $A000). `$0187` is the line, `$0189` the sound number (0 to $31), `$0179` the stadium, `$0111` the CHRGEN switch. Start goes back to state 3.

The text TEST MODE is at bank 4 $81AF (letters +$37).

### Result of the automatic scan: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 5 $AAFF: `lda 0127; and #48; cmp #48; bne AB0E; lda #04; ldy #01; sta (36),y; jsr CB16` (B + Up)
- bank 5 $ABB6: `lda 0127; and #42; cmp #42; bne ABC5; lda #04; ldy #01; sta (36),y; jsr CBCD` (B + Left)
- bank 5 $AC76: `lda 0127; and #44; cmp #44; bne AC85; lda #04; ldy #01; sta (36),y; jsr CC8D` (B + Down)

### Words in the program

These words were found as text: TEST MODE. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.

Seen in MesenCE (26 December 2026): TEST MODE opened with STADIUM, CHRGEN, PIC, SOUND, TEAM DATA, STAFF and MONITOR; `$21` = $0B. It worked on the first title screen (PUSH START BUTTON) before the demo.
