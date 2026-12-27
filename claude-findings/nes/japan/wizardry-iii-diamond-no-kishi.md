# Wizardry III - Diamond no Kishi (J)

Wizardry III - Diamond no Kishi (Japan).nes

- MD5: ac2a796a755eda7906c7510db3082c98
- SHA1: 7fa267ac3604dc7a0abd2d733746e37f775523aa
- SHA256: 4dc491872a55a301188ad23ef835472d7fc3951809afe4900784cdbc77b62a48

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FB86, RESET $FB52, IRQ $FEEE.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 2 $9135, bank 7 $FE4B. Buttons in `$19`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 2 $83DE: "By Kei Cross"
