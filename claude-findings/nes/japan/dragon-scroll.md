# Dragon Scroll - Yomigaerishi Maryuu (J)

Dragon Scroll - Yomigaerishi Maryuu (Japan).nes

- MD5: e923d5e059cc86a1a6865eb5e25438cc
- SHA1: f06be0fa8ef550fbd5caea90294c6adf149576f2
- SHA256: ec43032fab2dd0959b7018427e35fa4c96805994d1249da8ccd8cd27c4c7cf7d

## Secrets

All three secrets are in the **ending**, on a hidden page. How to open the page:

1. Finish the game and wait at THE END. Do not press Start.
2. The picture empties and a small figure walks through it. While it walks, hold exactly **A + B + Up** on controller 2.
3. A page with the prophecy of the god Narume opens. Enter the codes below there, on controller 1.

### The hidden love message

1. On the page press **A 3 times**, **B 9 times**, **A 6 times**, **B 9 times**.
2. Hold **A + Select**.
3. Press **Select** two more times.
4. The message appears:

> きみの しあわせを しんじて
> ぼくは きみのまえから さります
> しあわせに まこ、 のぶちゃんより

"Believing in your happiness, I am leaving you. Be happy, Mako. From Nobu-chan."

Confirmed in the emulator. The ending was reached there by changing the game's memory, not by playing to the end.

### A hint about it

1. On the page hold exactly **A + B + Select**.
2. Two lines appear: "あいことばは ・・・・ / ひみつが あるかも" ("The password is .... / There may be a secret").
3. **A** then starts the scenes of the ending again.

Confirmed: tried in the emulator.

### A second end scene

1. On the page hold exactly **A + B + Down**.
2. Three small figures carry a chest across the page and drop it. THE END appears again.

Confirmed: tried in the emulator.

## Technical details

Mapper 23, 8x16K PRG, 16x8K CHR. NMI $C066, RESET $C001, IRQ $C0D0.

Status: **from code; the three codes were run in MesenCE.**

Pad routine: the controllers are read at bank 7 $C48F. `$F5` new, `$F1` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Everything is in the **ending**, not on the title screen. An earlier version of this file had that wrong.

1. Finish the game and wait at THE END. Do not press Start, which goes back to the title.
2. The picture empties and a small figure walks through it. While it does, hold exactly **A+B+Up on controller 2** (bank 6 $9422).
3. A page with the prophecy of the god Narume opens. The codes below work there, on controller 1 (bank 6 $94F8-$95BF).

### Secret: the hidden love message

**Press A 3 times, B 9 times, A 6 times, B 9 times. Then hold A+Select, and press Select two more times** (tables at $9593 and
$9597).

> きみの しあわせを しんじて
> ぼくは きみのまえから さります
> しあわせに まこ、 のぶちゃんより

"Believing in your happiness, I am leaving you. Be happy, Mako. From Nobu-chan."

Seen in MesenCE: the message appears after the last press. I went to the ending by setting the game mode `$20` to 8 by hand on the title screen;
from there everything was done with the controllers.

### Secret: a hint about it

**Hold exactly A+B+Select:** messages $43 and $44, "あいことばは ・・・・ / ひみつが あるかも" ("The password is .... / There may
be a secret").

Seen in MesenCE: the two lines appear on the page. A then starts the scenes of the ending again.

### Secret: a second end scene

**Hold exactly A+B+Down** ($959B): three small figures carry a chest across the page and drop it, and THE END appears again.
