# Last Armageddon (J)

Last Armageddon (Japan).nes

- MD5: dd6b17de78f221582ad904cca0dfbfaa
- SHA1: f75ac9d0905c0bd0a7e219b9f4636e4962f8933d
- SHA256: 72935c1c7eac240ac3149c4fd79c634188584233b27218086bdc1e6c1f164d0b

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 4, 32x16K PRG, no CHR ROM. NMI $E705, RESET $E11A, IRQ $EC88.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$70`, `$72`, given back in X and Y; `$71` holds the new buttons. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The pad routine ($EEF4) is called from the frame routines at $E927, $EAE4 and $EC73. They compare `$71` with a list of allowed buttons at `$10` and note the matching line; no sequence is counted. The comparison at bank 31 $FF14 checks a reset vector.
