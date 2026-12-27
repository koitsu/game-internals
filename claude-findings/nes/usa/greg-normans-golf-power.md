# Greg Norman's Golf Power (U)

Greg Norman's Golf Power (USA).nes

- MD5: 0f91e47931c87d105d0dd06bac27c699
- SHA1: c50aa808d7c2df517df60a57e7c2f06bf3f0fb03
- SHA256: b9aa72fd5526ff6a0b7b57c5782eaa8143e2163e08bae5e1fd3afb4f386e6861

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $E155, RESET $FFF3, IRQ $E398.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 4 $9B98, bank 6 $8B20. Buttons in `$11`, `$95`, `$97`, `$07BF`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
