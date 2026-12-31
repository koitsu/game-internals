# Best of the Best - Championship Karate (U)

Best of the Best - Championship Karate (USA).nes

- MD5: 58c6103dbd20a4b7dd9f0d379c7051d3
- SHA1: f50e1448a551621596cca1bad2fa8c3ebce8bb1a
- SHA256: 89402cdd0faa6c70a9b699372a0593a4ef50eac3abdfd1afe454242fd193cf40

## Secrets

### OLRAC, or Carlo backwards

1. Choose NAME for player 1. **Left** and **Right** choose the place, **Up** and **Down** the letter.
2. Enter **two spaces, OLRAC and three spaces**. The space comes before A.
3. Choose MATCH. A hidden page appears: "Conversion on N.E.S by Movie Software (Perconti Carlo)", with the fax number of the company. OLRAC is the first name of the programmer, backwards.
4. Press **Start**. The match begins, and all three abilities are 99.

Confirmed: tried in the emulator.

## Technical details

Mapper 2, 16x16K PRG, no CHR ROM. NMI $D110, RESET $CDDC, IRQ $CDDC.

Status: **from code; run in MesenCE.**

Pad routine: the controllers are read at bank 15 $D3AE. Buttons in `$00`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bank 15 $D719 compares the name `$0409` with the text at $D70F ("  OLRAC   ") then calls $865D (the hidden page, which waits for a button) and sets `$0404`-`$0406` to $63 (99). It is called before each match ($CE75, $CEF1). A second name, "  LAYER   " ($D6FB), is not used.

### Emulator notes (December 2026)

The name was entered with the buttons. Before the match `$0404`-`$0406` were 28 1E 14; after the page they were 63 63 63.
