# Egypt (J)

Egypt (Japan).nes

- MD5: 9f30a716ccc3e6db2fefa6e3f91209cb
- SHA1: c62b6a6bf63839c3a1303e56bf82d2db63b10274
- SHA256: d03f392ce96a9fb5c3bd9ecbc87d34176b174548bb98c7069e64aead924dcfc9

## Secrets

### Picture and sound test

A screen where you can look at the game's pictures and play its music and sounds.

1. On controller 1, hold **B + Right** (no other button).
2. Keep holding and switch the console on, or press **Reset**. Hold until the test screen appears.

On the test screen use controller 1: **Up** and **Down** choose a line, **Left** and **Right** change the number, **A** plays the sound, **B** stops it.

The game itself tells you about this after you finish the normal rank: "SOUND TEST MODE / B.RIGHT.RESET".

Confirmed: tried in the emulator.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $81BF, RESET $8080, IRQ $FFF0.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 0 $87D6. Buttons in `$3A`, `$18`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: picture and sound test

RESET ($8080) starts task 3 of the table at $8145, which is $83F7. The first time (`$83` = 0) it draws the opening picture, waits one frame and runs $8434: `lda $39; cmp #$41; bne; jsr $B6ED`. `$39` is controller 1, held; $41 is B + Right. $B6ED is the test screen. RAM page 0 is cleared at every start, so `$83` is 0 again after each Reset.

The text at bank 1 $C9D9 to $C9FC (letters +$5D) reads CHR AND SOUND TEST MODE / B.RIGHT.RESET. It stands next to NORMAL RANK CLEAR.

### Result of the automatic scan: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 0 $8A0D: `lda 18; eor (1C),y; sta 0202,x; iny; inx; inx; inx; inx`
- bank 0 $931F: `lda 18; cmp 9419,x; bcc 933D; cmp 941A,x; bcs 933D; lda 19; cmp 941B,x; bcc 933D`
- bank 0 $B23D: `lda 18; eor B27E,x; sta 18; lda 19; eor B28E,x; sta 19; lda 1A; eor B29E,x`

### Words in the program

These words were found as text: SOUND TEST, TEST MODE. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.

Seen in MesenCE (26 December 2026): a menu with CHR. and SOUND opened, after a Reset and also from power-on, when the buttons are held long enough (it came later than 500 frames, about 8 seconds). `$39` was 0 when read.
