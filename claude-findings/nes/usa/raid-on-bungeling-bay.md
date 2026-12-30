# Raid on Bungeling Bay (U)

Raid on Bungeling Bay (USA).nes

- MD5: a1ef584c59d23d9eead5d2ab0b6ed4a1
- SHA1: 91bf052d0649cc610a048750622d345605b74d0c
- SHA256: 1afcb866a6931b007d2c2c304d90c1196c019ef648bedf3b54b3b9766d7ab453

## Secrets

### Do not try the hidden credit

In the Japanese version **B + Up + Select** in the demo adds the line BY KIKU to the title screen. The same check is still in this version, but the text is missing. The screen turns grey and the game hangs until you press **Reset**.

Confirmed: tried in the emulator.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C04C, RESET $C000, IRQ $C2C0.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$50`/`$51` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

$C77D-$C77F, as in the first Japanese release. The text for the line is never copied. The code for the microphone is there too, but the NES has none.

Seen in MesenCE: a grey screen; Start did nothing; Reset helped.
