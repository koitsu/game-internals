# The Flintstones - The Rescue of Dino & Hoppy (U)

Flintstones, The - The Rescue of Dino & Hoppy (USA).nes

- MD5: 2e0e18349e965b3f0c029adc3c22ef6b
- SHA1: a8ec84fbd4b52b8157fbd7d89a600b52135643b9
- SHA256: cdd076fda744ca063211262a8d4789910172a284ddd6bb7362f36d9a276c6a15

## Secrets

No secret that you can use was found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

The DEBUG MODE of the Japanese version is still in the program, with a shorter code (Up, Right 3 times, Down 4 times, Left 2 times), but the title screen skips the check, so the code does nothing.

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $F944, RESET $F752, IRQ $01FD.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$E0`/`$E1` held, `$E2`/`$E3` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.

### Debug mode that is switched off

The title writes the d-pad to `$06AB` ($8863), and $8833 would compare it with the list at $8858 `08 01 01 01 04 04 04 04 02 02`. But Start goes from $86C2 with `jmp 8725` past the call at $86C5, and no other way there was found. So `$0306` stays 0, and the tests of controller 2 at $8144 (B stops the game, A one picture) never run. Compare the [Japanese version](../../japan/f-j/flintstones-the-rescue-of-dino-hoppy.md).
