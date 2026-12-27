# Sakigake!! Otoko Juku - Shippuu Ichi Gou Sei (J)

Sakigake!! Otoko Juku - Shippuu Ichi Gou Sei (Japan).nes

- MD5: 470b4422a045f480fdc7143659941732
- SHA1: b7e6cb8507275a8da8f578ee9797e82e6d8e6ccc
- SHA256: 9282e4f45e3903622712e2b325852f58556b7fa8d6fa179b3fc31e004459b4bf

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

Unused test code of the developers is still in the game, but nothing starts it.

## Technical details

Mapper 16, 8x16K PRG, 16x8K CHR. NMI $E1EF, RESET $E000, IRQ $E482.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E7CC. Buttons in `$23`, `$25`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Leftover: debug keys on controller 2 (bank 7 $E8F4, $E912), only active when bit 7 of the byte at $FFF0 is 0; it is $FF.
