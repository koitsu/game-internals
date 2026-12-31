# Son Son (J)

Son Son (Japan).nes

- MD5: f624795fda6d9229eec000a4737f7e65
- SHA1: 208e86563881f2969bf981b29cca5a9a81793add
- SHA256: ceb0afd2af8274b46d7c4266927923391035336d59d2bf0b447c0854b87b1c92

## Secrets

### Enemies cannot hurt you

On the title screen, hold **Down** on controller 2. While you hold it, press on controller 1:

**A 36 times, B 6 times, A 10 times** (52 presses).

Then start the game. One wrong button, or not enough presses, and nothing happens. You have only about 7 seconds before the demo starts, so you need more than 7 presses a second; a controller with rapid fire helps.
There is no sign that it worked. The code lasts until the title screen comes back.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $808A, RESET $8000, IRQ $8212.

Status: **read in the code and tried in MesenCE:** the code was accepted and the test for a hit was skipped every time; at a place where the same run without the code lost a life, the run with the code went on. A long game was not played.

Buttons: `$4E` controller 1, `$50` controller 2. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The code

- `$8412`-`$843D`, in the loop of the title: `$50` (controller 2) AND `$04` (Down), then `$4E` (controller 1) AND `$C0`. `$93` makes sure that the buttons are let go between two presses.
- Each press is compared with the list at `$84F4` (36 times `$80`, 6 times `$40`, 10 times `$80`), with the place in the list in `$0787`. A right press adds 1 to `$B8`, a wrong one sets `$0788` to `$FF`. All three are cleared at `$83AF`.
- `$B632` sets the carry when `$0788` = 0 and `$B8` = `$34` (52). Its five callers (`$B30D`, `$B43C`, `$B48A`, `$B4A8`, `$B4CE`) then skip the test of bit 0 of `$0433,x` (`$B1BF`) that leads to `$B734`, where the player is hit.
- MesenCE: with the code `$B8` = `$34`, `$0788` = 0, and `$B63D` (carry set) ran 441 times out of 441; without it 0 times out of 356.
