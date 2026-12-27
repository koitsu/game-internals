# The Bugs Bunny Crazy Castle (U)

Bugs Bunny Crazy Castle, The (USA).nes

- MD5: 87b9c24290c64d274b9b5db9c6fc2461
- SHA1: d145f3312331443fe0a53487bc2e8a372afa80f4
- SHA256: 61b1808f5e362b7d14b00291c438f7231b59cc129a16a131bd78808bd6a25f0e

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 4x16K PRG, 4x8K CHR. NMI $EF95, RESET $EC00, IRQ $EE71.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 3 $EEAB. Buttons in `$F5`, `$1C`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
