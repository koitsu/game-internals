# Ninja Kid (U)

Ninja Kid (USA).nes

- MD5: f6f5845f82a478356f8b2f5cc0079a93
- SHA1: c5919d7f0e3bb097fe9bced8dcd1e1c5e84e0456
- SHA256: 6da3ff099321fd2552c3940b60d179c0e545a917279864629792b962dcc5c246

## Secrets

### Endless lives

The same trick as in the Japanese version, [Gegege no Kitarou - Youkai Dai Makyou](../../japan/f-j/gegege-no-kitarou-youkai-dai-makyou.md). You still die, but you never lose a life.

1. Wait for the title screen.
2. Hold the first set of buttons and press **Reset** while you hold them.
3. Wait for the title screen again, and do the same with the next set, six times in all:

| Reset | Hold |
|---|---|
| 1 | **B + Left** |
| 2 | **B + Right** |
| 3 | **B + Up + Down + Left** |
| 4 | **B + Down** |
| 5 | **B + Right** |
| 6 | **B + Up + Right** |

- The third set needs Up and Down together. A normal controller does not allow that.
- Nothing on the screen tells you that it worked.
- After one mistake you must switch the console off and start again.

The buttons stand for the letters of the name BANDAI.

Confirmed: the game accepted the six sets in the emulator, and refused a wrong one. That no life is lost was tried in the Japanese version only; the code is the same here.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8537, RESET $800A, IRQ $8549.

Status: **read in the code; tried in MesenCE.**

Buttons: `$EB` held, `$ED` the ones before. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- The Reset code ($802A) calls bank 1 $F0C5. It compares the last buttons read, `$EB`, with the letters BANDAI (42 41 4E 44 41 49) at bank 0 $8004 and counts in `$FA`, which survives a Reset. After six `$FB` = $FF.
- When the hero dies, bank 0 $8222 looks at `$FB` and then does not take 1 from the lives (`$B2`).

### Seen in MesenCE

`$FA` went 1, 2, 3, 4, 5 and `$FB` became $FF. With a wrong second set `$FA` became $FF (locked).
