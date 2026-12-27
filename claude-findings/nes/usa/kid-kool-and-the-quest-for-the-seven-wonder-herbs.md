# Kid Kool and the Quest for the Seven Wonder Herbs (U)

Kid Kool and the Quest for the Seven Wonder Herbs (USA).nes

- MD5: 28e477d198c238a4395a08df044bd4eb
- SHA1: e8ec291946d01260f877ca3308020391194b7600
- SHA256: c6ae2f280fadbdf4c1aa933208d0b0cb83723d6eec3cd041694da9f86c51d166

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C154, RESET $C000, IRQ $C154.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 2 $89C4, bank 3 $8491. Buttons in `$052F`, `$C9`, `$C7`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
