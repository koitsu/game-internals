# Tatakae! Chou Robot Seimeitai Transformers - Convoy no Nazo (J)

Tatakae! Chou Robot Seimeitai Transformers - Convoy no Nazo (Japan).nes

- MD5: df8f2a2626eff8848dc3ed1d941388d4
- SHA1: 2c7c3e50725c8f9689ff29685e9244fe9b4f8c14
- SHA256: 4bcb5983ac666ff20051555c0a49d912705042abf68d278108847659e1bae9db

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $836C, RESET $8100, IRQ $840A.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8575. Buttons in `$F0`, `$F2`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
