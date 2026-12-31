# Exciting Boxing (J)

Exciting Boxing (Japan).nes

- MD5: 7bee90bbd3e0143f85eba3664d58b18c
- SHA1: 54c88b8a0f0333f4dcaea15ec6dfb9401a36df9f
- SHA256: d70c6fba96060aa6d7cb49140b45f49c8858e6a841d2f9ee4eb6de9a041744a3

## Secrets

### The eighth opponent

You need two controllers.

1. Win all 7 fights. The text of the ending appears.
2. While it is shown, hold exactly **A + Up** on **controller 2** and press any button on controller 1.

A masked man appears: THE DEATH MATCH OF HELL. IF YOU HAVE THE COURAGE TO CHALLENGE ME, PUSH START. After Start you are back in the menu; choose **V S MODE**. The card of the opponent says ALL UNKNOWN. If you win, you see another ending: YOU'RE KING OF KINGS.

Confirmed: tried in the emulator, with the number of wins and the results of the fights set by hand. Without controller 2 the button only leads back to the title. That the game is over at once if you lose comes from reading the code.

## Technical details

Mapper 75, 8x16K PRG, 16x8K CHR. NMI $E23C, RESET $E0DC, IRQ $FFF0.

Status: **from code; run in MesenCE.**

Buttons: `$030B` held, `$030C` new, `$030D` controller 2 held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

$F3AB `lda $030D; and #$CF; cmp #$88`, then $F3B7. Card: bank 6 $A5A3. Last ending: $F329. Number of wins: `$55`.

Seen in MesenCE (30 December 2026): `$55` = 6 by hand, and the end of a fight with `$51` = $08 and $F22B changed to `lda #$00` (a win). After the END page A + Up on controller 2 and A on controller 1 gave the page of the masked man; the control run went to the title. `$55` = 7 was written by hand again in the menu before V S MODE, because the saved number of wins was only 1.
