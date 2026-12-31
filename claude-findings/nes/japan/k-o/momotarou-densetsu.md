# Momotarou Densetsu (J)

Momotarou Densetsu (Japan).nes

- MD5: 637bd350bdbe2658509a3e2a863d2a0e
- SHA1: 2b3982477aa371593aea086a6e9a0c0aa0cdb9df
- SHA256: 48f8394c22f67b8c042459accaae771c8d13a92a2b70ccf5792f60523ef8fc76

## Secrets

Both are entered as a password.

1. On the title choose つづき (continue), then a speed for the text. The screen for the password (てんのこえ) comes.
2. Write one of the two sentences below.
3. Choose おわり.

### Music room

**すべてのきよくがききたいな** ("I'd like to hear all the songs"; よ is the large one)

The room ももたろう おんがくしつ opens. You can listen to all the music (おんがく) and all the sounds (こうかおん) by number.

Confirmed: tried in the emulator.

### Art room: all enemies

**すべてのてきがみたいな** ("I'd like to see all the enemies")

The room ももたろう びじゅつしつ opens. It shows the enemies of the game one after the other, each with its number (てきコード). Press **A** for the next one.

Confirmed: tried in the emulator.

### The short way

The game compares only the letters that you have written, so the beginning of a sentence is enough. The single letter **す** opens the music room, and **すべてのて** opens the art room.

Confirmed: tried in the emulator. With a wrong last letter in the full sentence, the old man only laughs at you, as with any wrong password.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C17A, RESET $C0EA, IRQ $C1E3.

Status: **the password check was read in the code and confirmed in MesenCE; the other button checks were only scanned automatically.**

Pad routine: the controllers are read at bank 15 $C4B1. Buttons in `$1F`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The controllers are read at bank 15 $C4B1; `$1F` is both controllers together. The places that were read are yes/no menus.

### Code of the two sentences

- The password is at `$051E`, one byte for each letter, and its length at `$0557`.
- Bank 11 $AF2E calls $BEA6, which goes through the word table at $BEE8 (addresses $BEEE and $BEFC). $BED9 compares each letter and ends as soon as `$0557` letters are the same; that is why a beginning is enough.
- `$051D` is the number of the sentence: 0 music room, 1 art room, FF none. $AF5C then opens the room.
- Bytes: `0c 39 12 18 06 25 07 2c 06 06 0f 01 14 ff` and `0c 39 12 18 12 06 2c 1f 0f 01 14 ff`.

### Seen in MesenCE

Seen in MesenCE (31 December 2026): both sentences, the beginnings す and すべてのて, and one sentence with a wrong last letter were written with the letters on the screen.
