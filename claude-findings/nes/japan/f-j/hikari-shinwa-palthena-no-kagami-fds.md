# Hikari Shinwa - Palthena no Kagami (J) (disk)

Hikari Shinwa - Palthena no Kagami (Japan).fds

- MD5: 46132bd343de7b172a430526353e7943
- SHA1: 3c3e9ada001961221013f2117d7c05350609ed18
- SHA256: cc890736a4e3612abf7e7e90e3554e09c242ce0c07353caf4d20db932b6598f1

## Secrets

### Haggle in the shop

1. In a shop hold **A** on controller 2 and speak into its microphone. It works once per visit.
2. The prices change. They go down if you are strong enough for the world you are in, and probably up if you are not. You need strength 1 in the first world, 2 in the second and 3 in the third.

Not tried yet in this version: the same code is in the game, and it works in [Hikari Shinwa - Parutena no Kagami](hikari-shinwa-parutena-no-kagami-fds.md).

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **from code.** Nothing was run.

Pad routine: the controllers are read at file 2 $89B0, file 2 $8D01. Buttons in `$0701`, `$0702`, `$16`, `$18`, `$00`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

File 3 $99B1: `$73` bit 2 (microphone) and `$F8` bit 7. $9CD0 chooses the price list from the table at $A5C5 with the strength `$0152` + 5 x world `$012F`.
