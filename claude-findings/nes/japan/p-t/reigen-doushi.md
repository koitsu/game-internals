# Reigen Doushi (J)

Reigen Doushi (Japan).nes

- MD5: 4e74727188be34026e893ce4a71df68f
- SHA1: 92a9f739693d4107ba072eeb588f7c69b0864b9e
- SHA256: a4d8b8b5285946df5aa0715852c19a955310a3a3e88357ee638c56416f741a99

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C000, RESET $FFB0, IRQ $0F00.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $AA51, bank 15 $C185. Buttons in `$1A`, `$19`, `$02`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

15:$F585 moves the cursor of a menu; 2:$9424 and 13:$B1D9 count how long Up or a direction is held. The same places as in [Phantom Fighter (U)](../../usa/p-t/phantom-fighter.md).
