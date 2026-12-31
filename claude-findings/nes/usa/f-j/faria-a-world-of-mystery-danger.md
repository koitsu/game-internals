# Faria - A World of Mystery & Danger! (U)

Faria - A World of Mystery & Danger! (USA).nes

- MD5: 71198f29b4be20429ea0d993c18057b1
- SHA1: 1c584f25e6c6b2b6dee1b6fe4a7688a48a0afe79
- SHA256: 50165bbac4dee251669280112be39fd6c262b485c8240327fdfe0ccfe1f20ea1

## Secrets

Choose NEW GAME, take a free place, and type one of these names. Capital and small letters matter.

### GaoGao: a very strong hero

You begin at level 29, with 250 life points, attack and defence at 100, and 99999 gold.

Confirmed: tried in the emulator. The values were read from the memory of the game.

### ENDING: everything already done

You begin with every event of the story marked as done.

Confirmed: the name works in the emulator (all the marks were set). What the game is like after that was not tried.

The [Japanese version](../../japan/f-j/faria-fuuin-no-tsurugi.md) has the same two with other names, and a third one with a picture and music. That one is missing here.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $CF35, RESET $FFD0, IRQ $FFD0.

Status: **read in the code; both names were tried in MesenCE.**

Buttons: `$F7`, `$2E`. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

The name is typed into `$6E00`. After it, 1:$AD55 calls the two checks:

- 1:$BC26 compares it with $BC53 (E3 C3 D1 E3 C3 D1 = GaoGao) and copies 25 bytes from $BC59 to `$6912`, and the gold to `$6962`-`$6964`.
- 1:$BC05 compares it with $BC20 (E1 EA E0 E5 EA E3 = ENDING) and sets `$695B`-`$695F` to $FF.

Letters: A = $DD, a = $C3, in the order of the alphabet.

### Test notes

GaoGao: `$6912` = $64, `$6914` = $FA. ENDING: `$695B` and `$695F` = $FF. Both were typed on the letter board.
