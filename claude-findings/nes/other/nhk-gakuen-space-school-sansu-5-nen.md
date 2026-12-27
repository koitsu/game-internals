# NHK Gakuen - Space School - Sansu 5 Nen (Jou)

NHK Gakuen - Space School - Sansu 5 Nen (Jou) (Japan).nes

- MD5: a853f0ca8995af0db0a40660cfda7a50
- SHA1: 5bd4019d518a1a05849e91fef6ea356f8279b154
- SHA256: 46bdf8ba5192484dba764109f1a992d9cab3d48773a9ab76470ea76cc6253830

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 547, 40x16K PRG, 16x8K CHR. NMI $E5AD, RESET $E500, IRQ $EE4E.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 39 $E77A. Buttons in `$0A`, `$0B`, `$0C`, `$0D`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
