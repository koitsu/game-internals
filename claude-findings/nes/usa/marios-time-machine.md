# Mario's Time Machine (U)

Mario's Time Machine (USA).nes

- MD5: 23554b2afb29e6883bfc0e21fd37270c
- SHA1: 1628f1ce80c1c118feb77cca71b69cdc54ce233f
- SHA256: 2963af6d5d794b37e140691701d30c5b39fc98bc94d35e8aee8dacbda9e7199f

## Secrets

No secret with a known use was found. The game was only checked by a script, except for one part, and nothing was tried in the emulator.

On one screen the game looks for **B + Select + Up + Left**, held together. This seems to make the A button work again there. Which screen it is, is not known.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F749, RESET $FAE4, IRQ $F489.

Status: **from code, not yet run.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $FAC4. Buttons in `$0424`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Hidden buttons at the end of one screen

Bank 0 $B0E8: when `$05C4` = $87 and you hold **B + Select + Up + Left** (`$6A`), `$1C` is set to 0. `$1C` stops bank 7 $D968 from reading A, so the combination gives a function back that had been switched off. On which screen this happens is not known.

### Other places with more than one button

- bank 0 $B0F0: `lda 0424; cmp #6A; bne B0E8; lda #00; sta 1C; rts; lda #B5; sta 08` (B + Select + Up + Left)
- bank 0 $B658: `lda 0424; cmp #01; bne B669; iny; cpy #06; bcc B672; ldy #00; jmp B672`
