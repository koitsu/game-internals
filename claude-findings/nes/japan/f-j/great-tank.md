# Great Tank (J)

Great Tank (Japan).nes

- MD5: 8b8c43637f994d3f385c4b74967759a1
- SHA1: 7fc8fbf49f4126fa0639ecbcd7330b0f69830715
- SHA256: 95515681917e94d3950a1abe8c9fb3598372314b06bf6768bf9c6e3f3ba49097

## Secrets

### Start at another place

The codes of the American version, [Iron Tank](../../usa/f-j/iron-tank-the-invasion-of-normandy.md), work here too: the list of codes and the part of the game that reads them are the same. Example: **2655337** is the start of the game.

Confirmed: tried in the emulator with 2546971 (forest), 2000036 (islands with wooden bridges) and 1423142 (harbour). They start at the places that the American list gives. The wrong code 2546972 leads back to the title.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C21D, RESET $C000, IRQ $C306.

Status: **from code; run in MesenCE.**

Buttons: `$22` new, `$30` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Banks 1, 4, 6 and 7 are the same as in Iron Tank: check $FF6A, code maker $C568, lookup $C8AB, start table bank 1 $BF30. Bank 0 differs only before the lookup rows at $A0F0.

Seen in MesenCE (30 December 2026): PASS WORD, each digit chosen with Left and Right and entered with A, then Start.
