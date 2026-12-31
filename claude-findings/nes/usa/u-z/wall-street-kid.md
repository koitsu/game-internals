# Wall Street Kid (U)

Wall Street Kid (USA).nes

- MD5: 6daac011632dc64159a1583920dd711a
- SHA1: caba8f34159eba1ecff38dd7097218c63c240ad7
- SHA256: 385817e252c45e08b6b04cfaddaccc52f27b18a2cc2f7be5ce07af327b8dca6f

## Secrets

All three are passwords. On the title screen choose SAVED GAME. **A** types a letter, **B** takes one away, **Start** ends.

### See the ending

Password **ICHIFUJINITAKASANNASUBI**. The ending of the game begins at once.

Confirmed: tried in the emulator.

### Picture viewer

Password **SCREEN**. **A** shows the next picture. After the last one it begins again.

Confirmed: tried in the emulator.

### Music player

Password **MUSIC**. **A** plays the next piece of music. There are six.

Partly confirmed: in the emulator the game took the password and stayed on that screen; nobody listened to the sound.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $F95C, RESET $C000, IRQ $F9E2.

Status: **read in the code; tried in MesenCE.**

Buttons: `$16` / `$17`, `$18` / `$19`; both controllers count. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01. Pad routine: bank 7 $F8F1.

### Code

- The words are in a table at bank 7 $E7A8 (length, then the address of the routine; A = 0A). MUSIC goes to $E74E, SCREEN to $E76A, ICHIFUJINITAKASANNASUBI to $E795.
- $E74E plays the numbers 1 to 6, $E76A shows the pictures 0 to 13 (hex).

The Japanese version, [The Money Game II](../../japan/k-o/money-game-ii-the-kabutochou-no-kiseki.md), was read before; these words were not found there.
