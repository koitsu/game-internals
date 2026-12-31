# Solomon no Kagi 2 - Coolmin Tou Kyuushutsu Sakusen (J)

Solomon no Kagi 2 - Coolmintou Kyuushutsu Sakusen (Japan).nes

- MD5: 812940e682be87ab0346b14bd052d535
- SHA1: 69208654186a435f9961dacb97a4b47c74eaf116
- SHA256: 7678dd8bcd81b48942a6c908194d3de7ebf1201ecc12496af0d9879e142db137

## Secrets

### 50 extra levels and a sound test

1. The title is the screen with PUSH START. Press **Start** once to skip the story before it.
2. On the title hold **Select** and press **B ten times**.
3. A menu with ROUND and SOUND opens:
   - **Up** and **Down**: switch between ROUND and SOUND
   - **A** and **B**: change the number (hold **Select** as well to change the round by 10)
   - **Start**: play the round or the sound

The menu says "STAGE 101 TO 150". It is the same as in the [American version](../../usa/f-j/fire-n-ice.md).

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E003, RESET $E000, IRQ $E006.

Status: **from code; the main code was run in MesenCE.**

Pad routine: the controllers are read at bank 7 $F3F7.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

This is the Japanese version of Fire 'n Ice.

### Secret: extra levels and sounds

**On the title hold Select and press B ten times** (bank 0 $89B5-$89D0). The ROUND / SOUND menu opens. It is the same as in the [American
version](../../usa/f-j/fire-n-ice.md): you can play 50 extra levels and listen to the sounds.

Up and Down switch between ROUND and SOUND. A and B change the number; hold Select as well to change the round by 10. Start plays the
round or the sound (bank 0 $863D).

Seen in MesenCE: after ten presses the menu shows ROUND 11-1 and SOUND 00, with "STAGE 101 TO 150". After nine presses nothing happens. The title is the screen with PUSH START; press Start once to skip the story before it.
