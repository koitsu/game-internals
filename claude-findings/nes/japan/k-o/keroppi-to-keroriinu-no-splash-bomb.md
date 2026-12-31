# Keroppi to Keroriinu no Splash Bomb! (J)

Keroppi to Keroriinu no Splash Bomb! (Japan).nes

- MD5: cd15679ddbef1ef3d095e41822adcbba
- SHA1: 489dc6cff3a621f448769ca99ed8aca02a692de0
- SHA256: 5dcc2015f216586b14d387a075a604aec81adc835e07c3c30f4e0091fdb4b6ff

## Secrets

All three are passwords of 8 letters: press Start, choose つづきからする, type the word and choose おわり. The two dots ゛ are a letter of their own.

### Hidden mini-game

1. Type **れいくんけ゛えむ** (れいくんげえむ, "Rei's game").
2. Hold **A**, **B**, **Up** or **Left** on **controller 2** and choose おわり with controller 1.

Four numbers appear, and one of them is a miss. You choose one again and again; the game counts how long you avoid the miss.

Confirmed: tried in the emulator. Without controller 2 the game does not take the word.

### Sound test

Password **さうんと゛をきく** (さうんどをきく).

Confirmed: tried in the emulator.

### See the ending

Password **らすとた゛けみる** (らすとだけみる). The end of stage 4 and the ending come at once.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 4x8K CHR. NMI $C0DB, RESET $FFD9, IRQ $C149.

Status: **read in the code; tried in MesenCE.**

Buttons: `$F7` held on controller 2. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80. Pad routine: bank 7 $C324.

### Code

- The check is at bank 3 $9216, the words are at $936C-$9389. The 8 letters are at `$5F`-`$66`.
- さうんと゛をきく: `$B0` = 03. らすとた゛けみる: `$B0` = 14, `$45` = 4. れいくんけ゛えむ: only when `$F7` and 53 is not 0; then `$B0` = 17.

### Seen in MesenCE

For the test the words were written into `$5F`-`$66` by hand (cursor `$B7` / `$B8` on おわり) and ended with A.
