# Ninja Ryuuken Den II - Ankoku no Jashin Ken (J)

Ninja Ryuuken Den II - Ankoku no Jashin Ken (Japan).nes

- MD5: 3f228c866fcc4fde639e90ba82ac608e
- SHA1: 2c31f79577138772f389dc75d359a1162c07b742
- SHA256: 92a0dbae318f014ba4ad4a249b1a68ac703c9bc29249bb3ebcde6ac8899b18b4

## Secrets

### Sound test

1. Press **Start** in the opening until the title says PUSH START BUTTON.
2. Hold **A + B + Select + Up + Left**.
3. Press **Start** as well.

A screen with a small ninja and the words NINJA II, MUSIC-00 comes.

Confirmed: tried in the emulator.

### Two more sound tests

1. Press **Start** in the opening until the title says PUSH START BUTTON.
2. Do not touch anything. The title goes away and the opening comes again. This counts as one wait.
3. Press **Start** to come back to the title. Now do the sound test code from above, or wait again first.

What you get depends on how many times you waited:

- **once**: the same sound test, with a small red-haired girl.
- **two or three times**: a music player called NINJA RYUKENDEN II MUSICRUISE. It shows both figures, the name of the song (for example CHAOSIUM SWORD) and five moving bars for the sound channels.
- **four times**: the ninja again, and so on.

Hold **A** and press **Left** or **Right** to choose a song. In MUSICRUISE, **Start** goes back to the title.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $CE85, RESET $FB23, IRQ $CBF0.

Status: **from code, not yet run.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $C63E. Buttons in `$12`, `$0C`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Hidden screen on the title and sound test

- On the title screen hold **A + B + Select + Start + Up + Left** (held buttons $FA): bank 7 $D0C2 goes to a hidden part at $DB8C.
- Bank 7 $DCC3 has the controls of a sound test: A and B together with Left and Right change the numbers.
- Bank 2 $B208: **B + Select + Right** clears a value.

It was not proved that the first combination leads to the sound test.

### Other places with more than one button

- bank 2 $B208: `lda 12; cmp #61; bne B210; ldx #00; stx 0301; stx 0302; stx 03CB; rts` (B + Select + Right)
- bank 7 $D0C2: `lda 12; cmp #FA; beq D0ED; lda 13; and #10; bne D0E1; dec E1; bne D0B1` (A + B + Select + Start + Up + Left)
- bank 7 $DCC3: `lda 12; cmp #81; beq DCDC; cmp #82; beq DCE4; lda 13; cmp #10; bne DCC0` (A + Right)
- bank 2 $9EF6: `lda 0C; and #E0; eor (50),y; sta 0202,x; inc 0A; dec 08; bmi 9F09; dec 0B`

### Read again

The title loop $D0B1 runs 256 frames (`$E1`), then the demo comes and `$E0` goes up by 1. Held `$12` must be exactly $FA: hold five buttons, then Start. At $D0ED the value `$E0` AND 3 chooses: 0 gives `$CB` = $10 through $DB8C, 1 gives `$CB` = $11, 2 or 3 go to $DE2C. Then `$0700` = 1 and back to $D028. A normal Start makes `$CB` = 1.

No direct call to the sound test ($DCB0) or to bank 2 $B208 was found.

To test: title, hold A + B + Select + Up + Left, press Start: `$CB` = $10.

Seen in MesenCE (26 December 2026): title about 180 frames after a Start in the opening, five buttons held, then Start: `$CB` = $10 and the screen NINJA II / MUSIC-00. So `$CB` = $10 is the sound test. Playing a song and the values $11 and above were not tried.

Seen in MesenCE (26 December 2026): one title that ran out (`$E0` = 1): `$CB` = $11, the girl and MUSIC-00. Two (`$E0` = 2, reached by waiting only): MUSICRUISE, 00 CHAOSIUM SWORD. `$E0` = 3 (set by hand): MUSICRUISE too. A + Right went to 05 THE DARK EMPEROR; Start went back to the title.
