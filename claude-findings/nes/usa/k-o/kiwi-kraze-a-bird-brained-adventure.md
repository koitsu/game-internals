# Kiwi Kraze - A Bird-Brained Adventure! (U)

Kiwi Kraze - A Bird-Brained Adventure! (USA).nes

- MD5: 55a055b36291e944e6d7414b9836126f
- SHA1: 21c458b9a7192e0ca7b99778ab398cc02cd88a75
- SHA256: 8cfec9fe408039b68ac8a598197d4670ca74deecd09f70be892989102e429cf0

## Secrets

### Skip the first page

Not really a secret: when you switch on, the game shows a page with the names of the companies (KIWI KRAZE BY TAITO, PROGRAM, SOUND AND GRAPHICS BY SOFTWARE CREATIONS). After a **Reset** that page is left out.

1. Switch on and let the page come and go.
2. Press **Reset**. The game goes on without the page.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $07FD, RESET $FF00, IRQ $07FA.

Status: **from code; tests in MesenCE are noted below.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $C4C3, bank 7 $EE9D. Buttons in `$04B0`, `$11`, `$FE`, `$0200`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret name: HELLO

If the name in `$0300` is **HELLO** (bank 5 $A433, table $A59C `12 0F 16 16 19 20`, A = $0B), the game shows a page of its own from $A447, and then goes on to $A603, where it would have gone directly without the name. The text on the page begins with the word PROGRAM, so it looks like the names of the makers.

The routine is not called by a normal jump, so it is not known on which screen the name counts; `$0300` may be the name for the high-score list.

### Read again: HELLO is a mark in the memory, not a name

The section above had it the wrong way round. Bank 5 $A426, called from bank 7 $FB88 at the start of the program, compares `$0300`-`$0305` with the table $A59C (HELLO). If it is **not** there (power-on), the page at $A447 is shown, and at its end $A58E writes HELLO into `$0300`. If it is there (Reset), the page is skipped and the program goes on at $A603. No name is typed in anywhere, and there is no hidden page.

To test: switch on, wait until the page is over: `$0300`-`$0305` = 12 0F 16 16 19 20. Press Reset: the page does not come.

Seen in MesenCE (26 December 2026): after Reset the game goes straight to TAITO PRESENTS.
