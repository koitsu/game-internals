# Dragon Ball 3 - Gokuu Den (J)

Dragon Ball 3 - Gokuu Den (Japan) (Rev 1).nes

- MD5: 0bc3d5d7d1e7f2206ce1c157402ff944
- SHA1: cbec2dfc44ec97928048bce33055fae11314e9f4
- SHA256: 697c14da1378dcc231b836706c075fddd409ef2a7c25828b0062a21832a66be3

Dragon Ball 3 - Gokuu Den (Japan).nes

- MD5: b159f14af626566fe7d7944e9cb751b3
- SHA1: 6baf54dce8714fee91c767d6ce6592067b03c27e
- SHA256: b7f865e4f7e80064982979f16afc659d9607519b8b858482f3d02475fb986c2b

## Secrets

### Fights in the ending

While the ending shows the characters one after the other:

- At the **6th** picture press **A**. A small character with pink hair, a cap and glasses challenges you to a match with four cards.
- At the **17th** picture press **A**. Another match begins, against a fighter with black hair. You choose the number of cards, 1 to 5.
- At the **11th** picture hold **A** or **B** on **controller 2** and blow into the microphone. The person with long hair now has short hair.

Confirmed in the emulator, with the ending started by hand. The fights were not played to the end.

## Technical details

Mapper 16, 8x16K PRG, 32x8K CHR. NMI $C1AE, RESET $C0D8, IRQ $C233.

Status: **from code; run in MesenCE.**

Buttons: `$4A`/`$4B` held, `$4C`/`$4D` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

Bank 5 $B90B, picture `$054C` (from 0). Picture 5: enemy $46 ($B9BA). Picture $10: enemy 6 ($B9F5). Picture $0A: $B9E3. Read in the first release; Rev 1 has the same bytes.

Seen in MesenCE (30 December 2026, first release): the ending was started by writing $15 to `$3E` at $C19D. A at $B9BA gave `$0329` = $46, at $B9F5 `$0329` = 6, and both matches opened. A noise with A held on controller 2 changed picture $0A; the noise without A did not.

Leftovers that the byte $FFF0 switches off: $C122, bank 4 $889C, $CA95.
