# 8 Eyes (J)

8 Eyes (Japan).nes

- MD5: f0629c17b2de7ab1d5f0c434f0588c7e
- SHA1: a6e7be3bff296d0028597cba0510ef9690b3cab6
- SHA256: 1dafe2652523b8fcd37905da701dcf05f7bc36f466b33da1a2e13bff958d87d9

## Secrets

### Sound test on the pause screen

1. Play a stage and press **Start**. The pause screen with your weapons and the word PAUSE! comes.
2. Press **Right** or **Left** on **controller 2**. The number in front of PAUSE! changes (0 to 31).
3. **B** on controller 2 plays the number. **A** on controller 2 plays it on the other sound channel.
4. **Start** on controller 1 goes back to the game.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FA00, RESET $FF00, IRQ $FE09.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $F767. held `$0A` (pad 1) / `$0B` (pad 2), new `$08` / `$09`. Expansion controllers count as well.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: sound test on the stage select

On the screen where you choose the castle, **hold A+B on both controllers**. A number (00 to 31) appears.

| Controller 2 | What it does |
|---|---|
| Right / Left | number up / down (`$AC`) |
| B | play it as music or sound (`$7A`, sent to the sound player at $FD86) |
| A | play it on the other sound channel (`$8C`) |

You can still move with controller 1 and start a castle with Start. $C417 tests that A and B are the only buttons held on both controllers at the same time.

The [American version](../../usa/0-9/8-eyes.md) does not have this code.

### Other checks

During the pause menu Up+B and Down+B are normal functions (bank 6 $BA7F, $BA8D). The password screen works like the American one.

### Reset

No reset trick.

### Read again in the code (26 December 2026)

Why no number was seen in the first try: the code itself draws nothing. $C417 only sets `$BD` = 1. The number is drawn at $C4A4, and that part runs only after **Right or Left on controller 2** ($C476, $C487; new presses in `$09`). It writes two digits (tiles $30 to $39) to video address $2496. This is the same half of the screen where $C5CC writes the names (addresses $24xx), so it should be visible at the right of row 5.

`$AC` is not set to 0 by the code, so the first number can be any old value ($0F in the test). `$BD` stays 1 until the memory is cleared.

A and B must be pressed again after the code: the sound is started by a new press (`$09` & $80 to `$8C`, `$09` & $40 to `$7A`).

To test: castle screen (loop at $C3F8), A + B on both controllers in the same frame: `$BD` = 1; then Right on controller 2: `$AC` goes up by 1 and the digits appear; then B on controller 2: `$7A` = `$AC`.

### Correction: pause screen, no A + B needed

The text above calls it the castle screen; that is wrong. $C3EB (with the loop $C3F8) is called only from bank 6 $BB83, when Start is pressed in a running stage. `$BD` is also a pointer of the picture routine ($FA49 writes $05 to it), so it is already not 0 on this screen and $C410 goes straight to the sound test. The test for A + B on both controllers ($C417) is never reached.

Seen in MesenCE (26 December 2026): pause in the first stage: $C3EB ran, `$BD` = 05 without any code, $C417 never ran. Right, Right, Left on controller 2: `$AC` = 10, 11, 10 (hex) and 16, 17, 16 on the screen. B reached $C46F and A reached $C462.
