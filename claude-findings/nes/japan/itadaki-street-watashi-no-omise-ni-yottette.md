# Itadaki Street - Watashi no Omise ni Yottette (J)

Itadaki Street - Watashi no Omise ni Yottette (Japan).nes

- MD5: 87da8028fe2ad9d23a05d0ffb8c3a6fd
- SHA1: 26df0d8221c1ca1dc387f49c84feb957d71ee071
- SHA256: a7ba02e8b8a513f5b887dfd22f638984f4ee60d2a2e598bfe6b6ffcf2d7534a8

## Secrets

### Sound test

A screen where you can play the music and the sound effects.

1. Wait for the title screen.
2. On controller 1, hold **Select + Up**. Do not hold A or B.
3. Keep holding and press **Start**.

In the sound test: **Left** and **Right** choose the music line or the effect line, **Up** and **Down** change the number, **A** plays it, **B** or **Select** stops it. To leave, press **Reset**.

Confirmed: tried in the emulator.

### Turbo File menu

A menu for the Turbo File, a memory box that you could plug into the Famicom.

1. On the title screen hold **A**.
2. Keep holding and press **Start**. The menu has the lines SAVE, LOAD, KILL and EXIT.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C291, RESET $FFD8, IRQ $C304.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8AEE, bank 3 $B744. Buttons in `$024B`, `$0680`, `$0244`, `$0245`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: sound test

After Start on the title screen (loop at bank 0 $9692, new presses of all controllers in `$0251`), bank 0 $965F reads the held buttons of controller 1, `$0246`, and calls the table jump $C6F6 with the mask $E0. The table at $9667 is `9674 9763 9683 9763`: A, B, Select, none of them. A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

- $9763: normal start (B or nothing held).
- $9683 (Select held): `lda $0246; and #$08; beq $968F; ldy #$08; jmp $C456`. $C456 selects bank 6 and jumps through the table at $8008; entry 8 is $BBF7. Without Up it goes to $9763.

$BBF7 draws screen $0B (`lda #$0B; ldy #$1A; jsr $C3F4` at $BC0C, bank 4 $A95D, table $956F, stream $A0CD = SOUND TEST). The loop is at $BC54, its button table at $BCA8: A plays ($BCEB), B and Select stop ($BCE5), Up raises ($BCC1), Down lowers ($BCD4), Left and Right set the line `$0684` to 0 or 1. The numbers are in `$0680` and `$0681`.

### Secret: A + Start

$9674: calls entry $2C of bank 1 with A = 4, then entry $56 of bank 0, which is $931D, then `jmp $FFD8` (restart). $931D clears $6700 to $68FF and shows screen $20 of bank 4; it then runs through numbered parts (`$6841`, `$7EAA`). It was not read further.

### Result of the automatic scan: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 5 $9DE7: `lda 7160,x; cmp 0680; beq 9DB1; bne 9DA0; ldy #FF; sec; sbc #0F; iny`

### Words in the program

These words were found as text: SOUND TEST. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 0 $896D: "ITADAKI STRE"

Seen in MesenCE (26 December 2026): SOUND TEST opened, with the line "all songs written by t.ueno, programmed by ohnorita" (last name hard to read).

Seen in MesenCE (26 December 2026): A + Start on the title opened TURBO FILE with SAVE, LOAD, KILL and EXIT, and a list with one line, FREE, SIZE 8191. Nothing was saved. This is the screen at bank 0 $931D that was unknown before.
