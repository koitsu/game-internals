# Jeopardy! Junior Edition (U)

Jeopardy! Junior Edition (USA).nes

- MD5: e8b036f2612287ca05913537eff513c2
- SHA1: 5b4a9d5f3f125740d7bbd582e54dc55714576289
- SHA256: bcb9efdd66169e3c986867c89dbec76e67d211f5f6b7b11c8d953c0957c4a389

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 7, 8x16K PRG, no CHR ROM. NMI $E4B1, RESET $FF94, IRQ $E4C0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $9014. Buttons in `$1A`, `$19`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
