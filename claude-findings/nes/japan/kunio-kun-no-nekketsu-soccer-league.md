# Kunio-kun no Nekketsu Soccer League (J)

Kunio-kun no Nekketsu Soccer League (Japan).nes

- MD5: 54947cb5718ba8579e0c3a0a731f60e4
- SHA1: f47c60143992c5f2e36a31c5f290900c54dc346e
- SHA256: 39dac1bf5c234c052f044cad5f6de8e0bb5d66c8e0ff27045c37aeee34275661

## Secrets

### Super shots for the whole team

1. Play a match in the league (ねっけつりーぐ).
2. Press **Start** (pause).
3. Press **A, A, A, B, A, A, A, B, A, A, A, A, A, A, A**.
4. The box with the time shows **ひっさつOK** ("super shot OK"). Press **Start** to go on.

All six players of your team now have all the special skills, also the super shots.

Confirmed: tried in the emulator. The text and the changed values were seen; the shots themselves were not tried.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FFF1, RESET $FFF4, IRQ $FFF7.

Status: **read in the code; tried in MesenCE.**

Buttons: `$08` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- In the pause, bank 7 $CB5F compares `$08` with the 15 bytes at $CBC7 and counts in `$06FD`. It works only when bit 7 of `$57` is set (the league).
- When complete it writes $FF to the skill bytes of the six players: `$04F1`, `$04F3`, `$04F5`, `$04F7`, `$04F9`, `$04FB`. Bank 3 ($8546, $8581, $8DAC, $926B) tests single bits of them.

### Seen in MesenCE

First match against Korea: before the code the bytes were $40, $04, $20 ..., afterwards $FF.
