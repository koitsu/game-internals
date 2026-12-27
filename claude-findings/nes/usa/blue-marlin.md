# The Blue Marlin (U)

Blue Marlin, The (USA).nes

- MD5: a98a5b81ecc643bf55db238283d6895a
- SHA1: 44a5c6011f86ee7e71a1e0efabcf2382a7f90ef6
- SHA256: 2e093f3de9c0edffb48047e83fc79c4374a8fd8aa5af1a1fd13526caeab9aa0c

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E124, RESET $E000, IRQ $E1B4.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C030. Buttons in `$46`, `$48`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 7 $E057: "MEGUMI.MY.LO"
