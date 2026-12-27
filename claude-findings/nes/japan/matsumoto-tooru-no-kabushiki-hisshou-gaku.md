# Matsumoto Tooru no Kabushiki Hisshou Gaku (J)

Matsumoto Tooru no Kabushiki Hisshou Gaku (Japan).nes

- MD5: 33e69500355b2aa845b4f647c13e565f
- SHA1: 1b4683783dc4d2fc2ac33f4dc846abac86dfdfb4
- SHA256: c303524e819ca24097ff2a171141d47eb035c3bc0a8a75c4574375b88826186f

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $E263, RESET $FFA0, IRQ $E2EC.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $E4E9. Buttons in `$09`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
