# Michael English Daibouken (J) (disk)

Michael English Daibouken (Japan).fds

- MD5: 52e27306150e9a0a1ffd149b8766b205
- SHA1: 5c7eaf8d0ebdf61aba9b978c9a7841894831c924
- SHA256: b06baa25fe499325391cb012fd8dbef07fe628caa11da76590fc9e3a9dedfed1

## Secrets

### Watch the end picture

1. Switch on and wait for the title screen. It says PLEASE SET DISK B; leave side A in.
2. Hold **B + Select + Start** and press **A**.
3. After WAIT A MOMENT comes the picture of the cats with **SEE YOU AGAIN!!**. It stays there; press **Reset** to play.

Confirmed: tried in the emulator.

The rest of the game was only checked by a script, so other secrets may have been missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **from code; tests in MesenCE are noted below.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F5`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### End picture

On the title screen hold **B + Select + Start** and press **A**: `$61A2` = $0C, which loads the end picture.
An earlier version of this file said that the program goes back to the beginning. That was wrong.

### Other places with more than one button

- file 0 $D43F: `lda F5; and #80; beq D45F; lda F7; and #40; beq D45F; lda F7; and #10`
- file 0 $D445: `lda F7; and #40; beq D45F; lda F7; and #10; beq D45F; lda F7; and #20`
- file 0 $D44B: `lda F7; and #10; beq D45F; lda F7; and #20; beq D45F; lda #0C; sta 61A2`
- file 1 $8CFA: `lda F7; and #20; beq 8D09; lda F5; and #80; beq 8D09; jsr 8CF6; rts`

Seen in MesenCE (26 December 2026): on the title screen (PLEASE SET DISK B) the buttons ran $D457 once. WAIT A MOMENT appeared, and then the picture of the cats with SEE YOU AGAIN!!. Without the buttons the title stayed. The check runs only on the title; on the menus and in a level the buttons did nothing special.
