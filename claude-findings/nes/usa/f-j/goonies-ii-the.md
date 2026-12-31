# Goonies II, The (U)

Goonies II, The (USA).nes

- MD5: b416c2da2f7bfb9ca1d788d7b9412552
- SHA1: d43c1caf8cf7cdf1b878e2a2a3ed7a14f5841dae
- SHA256: 8fa4f395d20641a13d53770a1217d5696bd484aa85af5aec3452d470c9411c39

## Secrets

### Self-test of the cartridge

1. Hold **A + B** while you switch the console on or press **Reset**.
2. After about 5 seconds the screen says GOONIES2 ONE for a moment. Then the game starts normally.

It is a factory test and changes nothing in the game.

Confirmed: tried in the emulator.

### Leftover

Another message from the transceiver, for a button code on controller 2, is still in the game, but it cannot be reached.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C07C, RESET $C008.

Status: **from code; the self-test was run in MesenCE.**

Pad routine: bank 7 $D18F. `$04` new, `$06` held, `$05`/`$07` the same for controller 2.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: ROM self-test

**Hold A + B while the console is switched on or Reset is pressed.**

$CBBB tests this once after every reset. The game adds up all bytes of the 128K ROM, compares the sum with the value stored at
$CC59, shows the result for a few seconds and then starts normally. It is a factory test and changes nothing in the game.

Seen in MesenCE: after about 5 seconds the screen says GOONIES2 ONE.

### Leftover that cannot be reached: a different message from the transceiver

Bank 1 $954C: if controller 2 holds exactly **A + B + Down** when the transceiver is used, the usual hint for the room is
replaced by one of 16 taken at random. In this version they are only "FIND THE GOONIES WITH THE MAGIC LOCATOR DEVICE!" and
"I DON'T GIVE YOU ENERGY BECAUSE YOU HIT ME!".

It does not work from the console: controller 2 is only read separately when bit 2 of `$09` is set. `$09` is loaded at
$D422 from a table by `$0E`, and `$0E` is always 0 there, which gives 1 and joins both controllers into one.

### Other checks

| Where | What it does |
|---|---|
| $CE84 | Title: Select chooses, Start confirms |
| $E3C2 | Select switches between the game and the map/item screen |
| $E2A8 | Start pauses |
| Bank 1 $8EF0, $9379 | Adventure rooms: menu and cursor |
| Bank 6 $8299, $8828, $8C48 | Password and item screens |

Password: bank 1 $9668 needs two correct check characters and then unpacks items and progress. No word is treated specially.

### Reset

The [Japanese version](../../japan/f-j/goonies-2-fratelli-saigo-no-chousen.md) has the same self-test and the same leftover.

Besides the self-test, RESET keeps page 7 (high score) if `$07F0`-`$07FF` hold the values $F0-$FF. No Reset counter.
