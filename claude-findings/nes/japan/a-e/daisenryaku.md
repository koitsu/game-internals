# Daisenryaku (J)

Daisenryaku (Japan).nes

- MD5: 41f04b1a69cfe81129d3ed2933a73576
- SHA1: e32c903b543b4488419de27768744a58f940ecf9
- SHA256: ceeda2f033851fa3f31bafbc56a70121802486d3d4c6370f301e942fa45f782a

## Secrets

### Sound test

1. In the first menu move the arrow of the first box to its third line, the money.
2. Hold **Select** and press **B**. A list of sounds appears.
3. **A** plays the sound, **B** goes back.

Confirmed: tried in the emulator.

### The Corsair always wins

1. Attack with a Corsair. The game asks for the direction.
2. Hold **Select + Start** and press **B** last. A sound answers.
3. Choose the direction with **A** as usual. There is no battle: the target explodes and is gone.

Not tried yet: this comes from reading the game's code.

### Pause in a fight

Hold **Select** and press **B** while the fight is shown. The same again goes on.

Not tried yet: this comes from reading the game's code.

The American version, [Desert Commander](../../usa/a-e/desert-commander.md), does not have the first two.

## Technical details

Mapper 1, 8x16K PRG, 4x8K CHR. NMI $C009, RESET $C073, IRQ $C0F7.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$86` new, `$87` held, both controllers together. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Sound test: bank 6 $94D0 `cmp #$60` with `$7A` = 2, screen $95FB.
- Corsair: bank 6 $A017 (unit type 3 in `$03FA`), `cmp #$70`, `$5F` = 1; $D3D1 then calls $9137.
- Pause: $E1BE.

Seen in MesenCE: the list of sounds.
