# Dragon Slayer IV - Drasle Family (J)

Dragon Slayer IV - Drasle Family (Japan).nes

- MD5: 17cba0a4d3c56aa1a4500883980feee0
- SHA1: 0562a93c783ce624e3b41605112a2b5db911c041
- SHA256: 93eb0f901d4b3d66061c0ee9cae97b58e7a664b9ef6383f20acf264c5495e4f9

## Secrets

The American version is [Legacy of the Wizard](../../usa/k-o/legacy-of-the-wizard.md); it has the same code.

### Help mode

1. On the title screen press all eight buttons, shared over the two controllers: for example the four directions on controller 2, then **A + B + Select + Start** on controller 1. **Start** must come last.
2. In the game use an item when you have no magic left.

The next three times you run out of life, it is filled up again.

Partly confirmed: the game accepted the eight buttons in the emulator. The rest comes from reading the code. (Two opposite directions at once do not work on a normal D-pad; share them between the controllers.)

### More at the picture on the wall

At a certain place in the house, at the picture, press **A** to hear the 16 pieces of music one after the other. While the help is active, press **A + B + Left + Right** there, shared over both controllers: 16 of nearly every item, and a lot of gold and keys.

Not tried yet: this comes from reading the game's code.

### The ending

With a controller in the expansion port hold **A + Left + Right** on the title screen.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 206, 8x16K PRG, 8x8K CHR. NMI $D1FE, RESET $C000, IRQ $C000.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$20` both controllers, `$21` expansion port. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Title: bank 6 $AEDE `cmp #$FF` sets `$37` = $1A. Item without magic: $D5A8, `$37` = $FD. Help: bank 6 $B368. Picture: $E160 (music), $E172 `cmp #$C3` (items `$60`-`$6D`, `$5A`, `$5B`). Ending: bank 6 $AEEC `cmp #$83`.

Seen in MesenCE: `$37` = $1A. With Start pressed a little before the directions it did not work.
