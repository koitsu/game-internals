# Ninja-kun - Majou no Bouken (J)

Ninja-kun - Majou no Bouken (Japan) (Rev 1).nes

- MD5: 3d16c8ff5e7d009b0c5be1af7de0c1e7
- SHA1: 5b54b60c7632e6b4e1a96b09b44203031a219ab3
- SHA256: 6c37ecd92a5a018f10b3ac599888d194898e7048b108bb628e81cb0e0c2de392

Ninja-kun - Majou no Bouken (Japan).nes

- MD5: 8ec903043625acee58fea84ed24d20da
- SHA1: 3c619666d6e6f03946acab72f4feaf5fe6335ed8
- SHA256: 59dd04ad2f4d6a8e9963c5cb990dfa84b5faece2ec32cd562769509bb47c8c04

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $872E, RESET $8000, IRQ $87E6.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: bank 0 $C503. Held buttons in `$94` (controller 1) and `$95` (controller 2), those of controller 1 the time before in `$96`. $C51C copies the ones of the player whose turn it is to `$0400`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Correction: `$50` and `$51` are not buttons, as we wrote here before. They hold what the figure is doing.

`$0400` is copied to `$50` at $C8EF and moves the hero. In the demo it is filled from a list (`$8529`). No combination of buttons is tested, and Reset looks at none. Start and Select on the title choose and start the game (bank 0 `$DF80`-`$DF90`), and Start pauses (`$E019`).

### Version: first release

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $872E, RESET $8000, IRQ $87E6.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Ninja-kun - Majou no Bouken (Japan) (Rev 1).nes`.
