# Flying Hero (J)

Flying Hero (Japan).nes

- MD5: cb6be4f71fb19caee5cc5a6915ea3682
- SHA1: 8f8a362906e1430b017b184e4e23b3ba8ef1f061
- SHA256: 9381c36b68b5fef106358bb8912510f09988c55a61029981f8246ceed5fcf689

## Secrets

### Continue after GAME OVER

When **GAME OVER** is on the screen, press **Up, Up, Down, Down, Select, Select, Select, Select, Start**. You have about 8 seconds.

You go on in the same stage with 3 lives.

Confirmed: tried in the emulator. The code has a second place for this trick that gives 6 lives. It was not seen in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $D85D, RESET $D9FD, IRQ $DA50.

Status: **read in the code; tried in MesenCE.**

Buttons: `$95` held, `$97` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Bank 6 $8520 runs while GAME OVER is shown. It compares the new buttons `$97` with 08 08 04 04 20 20 20 20 10 at $8569. A wrong button starts the list again. The time is `$37` = $F0 steps of 2 frames.
- It is called at $83AF (lives `$0400` = 3) and $80F3 (when bit 7 of `$0583` is set, lives = 6). It does nothing when bit 4 of `$20` is set.

### Seen in MesenCE

The game was run to GAME OVER with one life; after the code `$0400` was 3 and stage 1 started again.
