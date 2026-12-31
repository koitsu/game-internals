# Kyouryuu Sentai Zyuranger (J)

Kyouryuu Sentai Zyuranger (Japan).nes

- MD5: be3d3640322205f0c91169fd9f1bc906
- SHA1: 654228fbc298260d680350634c93a4a05cb45834
- SHA256: fb23dc5b9e4d22c5cca8b68eb5aeff5ba78dc1ad46847772bdbf00810c1185eb

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $CF4F, RESET $FE00, IRQ $E8AB.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C665. Buttons in `$1A`, `$036B`, `$20`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

A script looked at all uses of the button variables; a person read the first 24 or so and the unusual ones. They are ordinary: menus, movement, pause or leaving a screen.
