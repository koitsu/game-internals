# Matsumoto Tooru no Kabushiki Hisshou Gaku (J)

Matsumoto Tooru no Kabushiki Hisshou Gaku (Japan).nes

- MD5: 33e69500355b2aa845b4f647c13e565f
- SHA1: 1b4683783dc4d2fc2ac33f4dc846abac86dfdfb4
- SHA256: c303524e819ca24097ff2a171141d47eb035c3bc0a8a75c4574375b88826186f

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $E263, RESET $FFA0, IRQ $E2EC.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$09` held, `$0A` newly pressed; pad routine bank 15 `$E4E9`. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Start in the trading command jumps to your own shares (bank 14 `$802A`), if you have any. Start is also tested while time passes (bank 15 `$C9F8`). The slot machine (bank 14 `$980D`-`$98F0`) has six winning combinations and reads no odd buttons.
