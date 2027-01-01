# Rockman 4 - Aratanaru Yabou!! (J)

Rockman 4 - Aratanaru Yabou!! (Japan) (Rev 1).nes

- MD5: 2030a47d0a30ec0ccccbb24e0aa2a5ad
- SHA1: e2013f52d8d1a68ddbe63bf39a39bfb31b110f27
- SHA256: 36f06bce77e2b1d523ab10813177ab15137b367322f03f8b45468238945fea32

Rockman 4 - Aratanaru Yabou!! (Japan).nes

- MD5: 75e1d0a0b90c1099be6a650d5cd6e205
- SHA1: 8783fd948330a130ba2074f3dff435d479b6a19c
- SHA256: a3651200431be955896ada9152a0499e0f10a090db290e8ddf737215e80df712

## Secrets

No secret that you can use was found. All places where the game looks at the buttons were read in the code. Nothing was tried in the emulator.

- STAGE SELECT is a line of the ordinary menu after game over.
- A small tool of the makers for changing the colours is still in the program, but nothing opens it.

## Technical details

Mapper 4, 32x16K PRG, no CHR ROM. NMI $C000, RESET $FE00, IRQ $C149.

Status: **from code: all places that look at the buttons were read; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 31 $C388. `$14` / `$15` = new buttons of controller 1 / 2, `$16` / `$17` = held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Places with more than one button

- bank 18 $83BC: `ldx 00; sbc (CE),y; cmp (AE),y; bcs 8376; ldy B6,x`
- bank 24 $A088: `lda 00,x; cmp (D3),y; cmp 00,x; sbc (00),y; sbc E2,x`
- bank 28 $8073: `lda 00; cmp B180,y; bcc 807D; iny; bne 806A; sty 9F; rts; sty 04`
- bank 28 $806A: `lda 01; cmp B100,y; bcc 807D; bne 807A; lda 00; cmp B180,y; bcc 807D; iny`

### Words in the program

These words were found as text: STAGE SELECT. They can be part of an ordinary menu; no button code that leads to them was found.

### Version: first release

Mapper 4, 32x16K PRG, no CHR ROM. NMI $C000, RESET $FE00, IRQ $C149.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Rockman 4 - Aratanaru Yabou!! (Japan) (Rev 1).nes`.

### STAGE SELECT

It belongs to the game over menu. The controllers are read at bank 31 $C388. Controller 2 (`$15`, `$17`) is read, but nothing uses it.

### Colour tool that nothing opens

Bank 28 $BA17, entry 4 of the jump table at $A000 ($A009 `jmp 9A17`). B goes to the next colour (`$10`, 0 to $17), A changes it (`$0600`), Start leaves. No call of $A009 or $8009 was found in the ROM. The [American version](../../usa/k-o/megaman-iv.md) has the same tool.
