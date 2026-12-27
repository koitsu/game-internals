# Moulin Rouge Senki - Melville no Honoo (J)

Moulin Rouge Senki - Melville no Honoo (Japan).nes

- MD5: 11ffd31de89848f14998fa362ac1f581
- SHA1: 045d479752f989c8bbbd7517a30614bb00ed0aaf
- SHA256: e9a1beebb185344234703fd5476356121d2a6983b916398965e2ad637eace6ee

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $FDDA, RESET $FDF3, IRQ $FC8E.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F147. Buttons in `$02`, `$00`, `$03`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
