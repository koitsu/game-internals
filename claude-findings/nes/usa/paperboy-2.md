# Paperboy 2 (U)

Paperboy 2 (USA).nes

- MD5: ddcbe922abbe0b1b9254b2e05b5d93be
- SHA1: 8b0dff07a37d1b992241c3c37c6a0c8f4ee2b887
- SHA256: 3ff132b2f891c5e89d51e7ec92a7173dbb71e3e3f35f8c23f5b02dda70cae1cf

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 16x16K PRG, no CHR ROM. NMI $CA2E, RESET $CA69, IRQ $CA68.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $CB76. Buttons in `$E3`, `$A5`, `$A6`, `$E6`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
