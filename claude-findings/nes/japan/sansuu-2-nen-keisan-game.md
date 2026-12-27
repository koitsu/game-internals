# Sansuu 2 Nen - Keisan Game (J)

Sansuu 2 Nen - Keisan Game (Japan).nes

- MD5: f407916cbfde6b970b859f5d55df47ec
- SHA1: 09870979f5edc9f6b51523f906026c2ae887c502
- SHA256: 3be3fb6a8531e085a0d51269614ff302d44c4a9253023d649dcf25ad542313f0

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 185, 2x16K PRG, 1x8K CHR. NMI $808E, RESET $8000, IRQ $8000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $80B9, bank 0 $825F. Buttons in `$10`, `$0E`, `$12`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
