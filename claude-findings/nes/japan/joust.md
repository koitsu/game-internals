# Joust (J)

Joust (Japan).nes

- MD5: 3277be6bf20087e2dc60f3a65fc8c8f3
- SHA1: 3f58d5a3967dd5f144db11bc9e9ab9328c0197be
- SHA256: 10251fdeafa409d0c5d88a886d82745fb60b456fda5d2a592bf337bf05c69b20

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C065, RESET $C000, IRQ $C174.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $C165, bank 0 $D086. Buttons in `$00`, `$01`, `$0200`, `$0201`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
