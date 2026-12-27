# Pachinko Daisakusen (J)

Pachinko Daisakusen (Japan).nes

- MD5: cc2e4a95311891cd9a51d206ee1794f2
- SHA1: 8c5940f6cd2a88a3bbc104b677551372cd6c9a53
- SHA256: 564732741c36882904d29990e7854482f09b5d4633c3a14af2853c026ba88420

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C000, RESET $FFB0, IRQ $0000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C0B9. Buttons in `$1E`, `$1F`, `$00`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
