# Chaos World (J)

Chaos World (Japan).nes

- MD5: 7e75a07ce89cbd1c52d42ccc16fe7540
- SHA1: 2e37cbf4c6970bfe78fb1aa2a93b07ab2778f6c5
- SHA256: a39be64a339d327926458c3da90579c8f2dc90b7353020aa507be6eee8fb2233

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, 16x8K CHR. NMI $C1C1, RESET $FFD8, IRQ $FFD8.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C2F8. Buttons in `$04`, `$06`, `$07A0`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
