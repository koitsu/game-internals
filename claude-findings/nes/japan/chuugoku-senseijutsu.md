# Chuugoku Senseijutsu (J)

Chuugoku Senseijutsu (Japan).nes

- MD5: 2378cecd004c7491a07066ae777cf80d
- SHA1: f9300f12a57f328532834d625d595810fb01c9e4
- SHA256: 76847b6c0dc720ef9a78d032a063d23051fd6f04b2654db0866262685e929482

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C369, RESET $C00A, IRQ $FFF9.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C3AC. Buttons in `$06`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
