# Cycle Race - Road Man (J)

Cycle Race - Road Man (Japan).nes

- MD5: df86da06b59d6fdb9302b62f01fb3af3
- SHA1: 4b322c330aff41edec73aef0de15f3119063eefe
- SHA256: a1bb11c478fa1738f619cdd6790ced22df41cf039bcb2436df52f04a582795eb

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C000, RESET $C006, IRQ $C00C.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C206. Buttons in `$10`, `$12`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
