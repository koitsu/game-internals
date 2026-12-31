# Bakushou!! Jinsei Gekijou (J)

Bakushou!! Jinsei Gekijou (Japan).nes

- MD5: 900d87bf63a3565ec9c17e218983bed3
- SHA1: c58c608bdc0e6a9a1ae17e9a92328e65b6d29896
- SHA256: 014e6e20385eae9479a3d3a5f35c1bc81a85a75b491bd0dc1563112743cd41bc

## Secrets

### The singing contest does not listen well

One of the events is a singing contest for children. The game tells you to sing the words on the screen into the microphone of controller 2, in time with the tune. By the code it does not matter what you sing: one short noise during the song, for example blowing, already counts as singing.

This is a normal event of the game; only the shortcut is hidden.

Not tried: the event was found by reading the game's texts and code.

## Technical details

Mapper 33, 16x16K PRG, 16x8K CHR. NMI $C613, RESET $C000, IRQ $C000.

Status: **read in the code.** Nothing was run.

Buttons: `$3A` held, `$3C` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

- $C545 reads the microphone (bit 2 of $4016) into `$8F` in every frame.
- Scene 3, bank 14 $803B: during the animation `$8061` looks at `$8F`. With noise the result `$54` = 1, without 2. The next scene, $8073, tests `$54`: with 1 the list of visited places is cleared and the cursor starts at a fixed place.
- Scenes are started by codes $60-$7F in the texts ($D1FD). Code 64 = scene 3 stands in bank 4 at $848A, after the words of the song.
- The event begins at about $83F9 in bank 4: ﾁﾋﾞｯｺ ｳﾀｶﾞｯｾﾝﾆ ｼｭﾂｼﾞｮｳ, "use the microphone of controller 2, watch the words and sing with the tune", then the jury: ﾕｳｼｮｳﾃﾞｽ (you win, with a prize) or ｻﾞﾝﾈﾝﾃﾞｼﾀ. The texts are half-width kana (JIS X 0201).
