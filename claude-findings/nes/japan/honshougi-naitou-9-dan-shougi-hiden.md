# Honshougi - Naitou 9 Dan Shougi Hiden (J)

Honshougi - Naitou 9 Dan Shougi Hiden (Japan).nes

- MD5: a603888cc93a57cb9eb28533364ce208
- SHA1: 8e6304af20f3733627c346ddc7eda4b71ad148b6
- SHA256: 77370388d5851a3be8816d63d7fa285738e86e20e0d3e36e90348e5eb9e279e3

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C239, RESET $C000, IRQ $C000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $FFE0. Buttons in `$DA`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
