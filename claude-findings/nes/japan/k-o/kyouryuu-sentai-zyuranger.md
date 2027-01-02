# Kyouryuu Sentai Zyuranger (J)

Kyouryuu Sentai Zyuranger (Japan).nes

- MD5: be3d3640322205f0c91169fd9f1bc906
- SHA1: 654228fbc298260d680350634c93a4a05cb45834
- SHA256: fb23dc5b9e4d22c5cca8b68eb5aeff5ba78dc1ad46847772bdbf00810c1185eb

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $CF4F, RESET $FE00, IRQ $E8AB.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: bank 7 $C626. Held buttons in `$1A` (controller 1) and `$1B` (controller 2), new ones in `$1E` and `$1F`. Copies in the game: `$036B` and `$0367`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Every use is ordinary: the title (Select and Start, bank 5 $A8DD and $A910), the small games for one or two players (bank 5 $85BF to $9F0E), the menus (bank 1 $8456, bank 7 $C510), the pause (Start, bank 7 $C5FD), and moving, jumping and shooting.

The password has three signs, each with three pictures, so there are 27 of them. Bank 1 $816D accepts eight. The game shows the same eight itself (table at bank 7 $C5C0): four places in the game, each with `$B5` = 0 or 1.

Bank 7 $C652 would start the game again when Start is pressed with Select held. No call or jump to it was found. Reset looks at no buttons.
