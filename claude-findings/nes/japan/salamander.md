# Salamander (J)

Salamander (Japan).nes

- MD5: dd2402c85a1c5ee35cb078a21e5ba346
- SHA1: 66abb299e94ac2269e20a058c37b122c26e1c563
- SHA256: d429bfd6d01619539b79a17ea5124e8e735993fe95e50ca90cae564f818fb8f3

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 73, 8x16K PRG, no CHR ROM. NMI $E678, RESET $E612, IRQ $E704.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $EA32. Buttons in `$F5`, `$058F`, `$0A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
