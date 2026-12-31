# Final Fantasy III (J)

Final Fantasy III (Japan).nes

- MD5: ec81c6820151ff0e148840cc56f9a520
- SHA1: 31a8397a4c33833aa8eeaa0e150e8f6f562ffd16
- SHA256: 262a98737975df25fff80ad91090c3da039d2828035c6253140d2c5f3b176ea2

## Secrets

### Hidden picture when you switch on

1. Hold exactly **Select + Start + Up + Left**.
2. Switch the console on while you hold them. It does not work with Reset.
3. Let go of **Select** only. Take your time, but do not let go of another button first.
4. The text **BY:NASIR** appears in blue on black. It is most likely the signature of a programmer.
5. **A** or **B** goes on to the normal game.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 32x16K PRG, no CHR ROM. NMI $0100, RESET $FF48, IRQ $0103.

Status: **from code; the picture was run in MesenCE, and the user confirmed it.**

Pad routine: the controllers are read at bank 31 $D28D. `$20` held; `$22`-`$25` count presses of Select, Start, A and B.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: hidden picture when you switch on

**Hold exactly Select+Start+Up+Left while you switch the console on. Then let go of Select only** (bank 29 $980F).

A picture made of 128 tiles, 16 in a row, appears ($9826, $986B). A or B leaves it and the game starts normally.

- The check is called once, at bank 31 $C0AC, before the opening.
- It is skipped when `$FA` is $77, and the game writes $77 there right after the check. So it works after switching on, not
  after Reset.
- While Select is still held the code just waits, so you have time. If you let go of any other button first, it gives up.

The picture is the text **BY:NASIR** in blue on black, most likely the signature of a programmer called Nasir.

### Other checks

The airship trick of Final Fantasy II is not in this game.
