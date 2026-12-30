# Touhou Kenbun Roku (J)

Touhou Kenbun Roku (Japan).nes

- MD5: cf89ce8c4db5ca595b67d2a3aa4a0d1a
- SHA1: 942da4536b30c368184be5b0094f397c101fcf2d
- SHA256: 120d406ff4a987d3acb0aacfdb8fdba6224a6508d8f66b79a171bf45cbca1848

## Secrets

All of them use controller 2.

### Sound test

1. Hold **A** on controller 2 and switch the console on or press **Reset**. A purple screen with a camel appears.
2. On controller 2, **Left** and **Right** choose one of the two lines, and **Up** and **Down** change its number.
3. On controller 2, **A** plays the sound of one line and **B** the music of the other.
4. **Select** on controller 1 stops the sound.

Confirmed: tried in the emulator (the screen, the choice, A and B; not Select). What was heard was not checked.

### A day that never ends

Hold **B** on controller 2 and switch the console on or press **Reset**. Instead of the game you see a green plain, and later a palace. The light changes from day to evening to night, again and again, with sounds. Nothing else happens. No other way to this scene was found in the code.

Confirmed: tried in the emulator.

### Black and white

Hold **B + Up** on controller 2 at any time in the game. The picture changes between colour and black and white about four times a second. Let go when you like it, and it stays that way.

Confirmed: tried in the emulator, before the title screen.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C046, RESET $BFD0, IRQ $C08B.

Status: **read in the code; tried in MesenCE.**

Pad routine: bank 7 $C373. Buttons: `$04`/`$05` new, `$06`/`$07` held (controller 1/2). Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Bank 7 $C0E6: runs once after a reset. `$07` = $80 (A on controller 2) leads to state `$02` = 5, `$07` = $40 (B) to states 6 and 7, anything else to 4, the game.
- State 5, bank 7 $C122-$C236: the sound test. `$12` is the line, `$13` (0 to $1E) and `$14` (0 to $31) the numbers. A calls $C679, B calls $C6DA. $C19A: Select on controller 1 calls $C74A.
- State 7, bank 4 $BC78: the scene. `$BF` counts through the times of day and goes back to 0 at $BCA9.
- State 4, bank 7 $C114: while `$07` = $48 (B + Up), every 16 frames bit 0 of the screen register copy `$09` (black and white) is flipped.

Seen in MesenCE: `$02` = 5 and 7; the scene was watched for about 12,500 frames; `$09` changes between $1E and $1F.

The numbers at bank 0 $99C9 are the four seven-digit codes of the normal CONTINUE.
