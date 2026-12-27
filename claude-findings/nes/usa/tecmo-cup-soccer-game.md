# Tecmo Cup - Soccer Game (U)

Tecmo Cup - Soccer Game (USA).nes

- MD5: 6aebf29791156f7f46e1de87801934e7
- SHA1: 1b66a0255725fe815e62c47f41bc42f3af9c6d6e
- SHA256: a5f59fa2f6ffad288e0fbe48fb21dc66338824869a5f11de6edcbedb5c9445d0

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $8002, RESET $FFC0, IRQ $8002.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $81DC. Buttons in `$0301`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
