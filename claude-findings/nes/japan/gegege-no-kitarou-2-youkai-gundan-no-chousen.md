# Gegege no Kitarou 2 - Youkai Gundan no Chousen (J)

Gegege no Kitarou 2 - Youkai Gundan no Chousen (Japan).nes

- MD5: fc09f818b3426a25ecbc93c43dfa0859
- SHA1: 8768b86606d40c340e94c93e3b4bcc76333816bd
- SHA256: 058f78b87f2f9cf61968f51547f4ccb344f59e5be9f17ce79fbea73b70ffb2a2

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 152, 8x16K PRG, 16x8K CHR. NMI $CD14, RESET $C100, IRQ $CE6B.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C561. Buttons in `$56`, `$02`, `$54`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
