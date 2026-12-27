# Defender of the Crown (U)

Defender of the Crown (USA).nes

- MD5: 6b82bef45f16c14588193f88d35bb459
- SHA1: ed16b99434a3ddcf693de7ac7675429f727a5135
- SHA256: 4a3f7bfea248cc7bcd874422c5853d7b0b106250b22a91ce62410d145a421140

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

The game's text contains the words SECRET. They may belong to an ordinary menu; no button code that leads to them was found.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C0C9, RESET $C000, IRQ $C0DF.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C453. Buttons in `$3A`, `$3B`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SECRET. They can be part of an ordinary menu; no button code that leads to them was found.
