# Flight of the Intruder (U)

Flight of the Intruder (USA).nes

- MD5: 61ddd2b9df4ce17b97fd92d463b0ee79
- SHA1: a1ab935cc64465783c0812b8df146543d84bcc80
- SHA256: 754ec9a8c29d7c2fb8fc5f4fa9309349a9e7b8f5e77f70603f4a7460968911b8

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C600, RESET $C000, IRQ $C68B.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $CAEF. Buttons in `$0520`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The button variable `$059E` that the script found is wrong, so its search says little.
