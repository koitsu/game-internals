# City Connection (U)

City Connection (USA).nes

- MD5: 2ab7e59e74c5d83c435a74bb62b4f116
- SHA1: ecb70cafecdd774359f756d242007055d98d248a
- SHA256: d06104a064e774fa3e3a1571013c568bb354e09eb3966960d36b80f12b5096a1

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $838D, RESET $D000, IRQ $842E.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $812F. Buttons in `$19`, `$1D`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
