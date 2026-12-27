# Shuffle Fight (J)

Shuffle Fight (Japan).nes

- MD5: d508799719262a54a039aa1431f036da
- SHA1: b7217fd5d570afec12d3e46855537444c98935b1
- SHA256: 87e16063915733886138ea57ddc49b810ce8d3233f0d657a84daff9d7d30dba4

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 16x16K PRG, no CHR ROM. NMI $CD0F, RESET $FD0E, IRQ $D65F.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C2AB. Buttons in `$1F`, `$1E`, `$20`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
