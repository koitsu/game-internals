# Super Mario USA (J)

Super Mario USA (Japan).nes

- MD5: 0cb4ff655d13f9240a56f44bc960b57d
- SHA1: 8f0db8c74c53a883bc4e67ba2429fb419258ac19
- SHA256: 832984e58c2ecd629ea6f89b13b1a1357c181c2ec8bdf2b93c59ad97bb718711

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $EB94, RESET $FF50, IRQ $FFF0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F689. Buttons in `$F5`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
