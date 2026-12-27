# Faria - A World of Mystery & Danger! (U)

Faria - A World of Mystery & Danger! (USA).nes

- MD5: 71198f29b4be20429ea0d993c18057b1
- SHA1: 1c584f25e6c6b2b6dee1b6fe4a7688a48a0afe79
- SHA256: 50165bbac4dee251669280112be39fd6c262b485c8240327fdfe0ccfe1f20ea1

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $CF35, RESET $FFD0, IRQ $FFD0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $CAA7. Buttons in `$F7`, `$2E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
