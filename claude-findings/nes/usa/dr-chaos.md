# Dr. Chaos (U)

Dr. Chaos (USA).nes

- MD5: 1ede0960079eb319a6baa8a0d35f6549
- SHA1: 4d21723483633164647158fb45068b88d3f7c8d0
- SHA256: 8bd25fec2fc8c85f85afcd4f4022545e9060551c08b9a16213bc4df0d5c5d01f

## Secrets

### See the password at any time

1. Press **Start** to pause.
2. Press **A** or **B**. The password is shown. **A** or **B** goes back.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C000, RESET $C815, IRQ $0700.

Status: **from code.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C30E. Buttons in `$1F`, `$1E`, `$5A`, `$7D`, `$00`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bank 7 $CB9A: `$1F` and $C0, only if `$75` is 0.
