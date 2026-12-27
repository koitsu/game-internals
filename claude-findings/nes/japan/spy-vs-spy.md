# Spy vs Spy (J)

Spy vs Spy (Japan).nes

- MD5: 7786c3ee39adf0dce438480a158e650f
- SHA1: 465c5f4373a525f918b34adf8a2bc2737adb9c12
- SHA256: 36d280cbe89b4e4fd1cae5f9634f3366878a381a661a0d019d470637d4d5608c

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 185, 2x16K PRG, 1x8K CHR. NMI $8092, RESET $8000, IRQ $FEED.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $80E6. Buttons in `$09`, `$0A`, `$0B`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
