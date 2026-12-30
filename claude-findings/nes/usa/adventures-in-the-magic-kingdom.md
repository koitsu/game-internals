# Adventures in the Magic Kingdom (U)

Adventures in the Magic Kingdom (USA).nes

- MD5: 126a1e587eca638d31154f4a5c047231
- SHA1: abea0f4ed7cf6a6d120d8fcf780a47a890d90ec1
- SHA256: 8822c757f5e11c6af4bcfcf836585d5ba3371e87367609cb9627a000d56f6978

## Secrets

### Restart from the ending

1. Wait for the last picture of the ending, with the word "End".
2. Press **A + B + Select + Start** together, all in exactly the same moment. It may take a few tries.
3. The title comes back. It does nothing else.

Confirmed: tried in the emulator. (The ending was started there by hand.)

### Leftover

Two test screens of the developers are still in the game, but they cannot be opened.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C000, RESET $FFD8, IRQ $C000.

Status: **from code; the restart was run in MesenCE.**

Pad routine: the controllers are read at bank 7 $C37B. new `$F5`, held `$F7`. Controller 1 only.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: restart from the ending

On the last picture of the ending, with the word "End", press **A, B, Select and Start together**. The game restarts and the title comes back ($89E9, bank 5: `$F5` = $F0, then `jmp $FFD8`).
All four must be new in the same frame, so it may take a few tries. It does nothing else.

Seen in MesenCE: the four buttons brought the title back, and a new game could be started. With only three of them (A, B, Select) the picture stayed. I started the ending by
hand from the title screen, not by finishing the game.

### Leftover: two developer screens

No code leads to them, so they cannot be opened with buttons.

| Address | What it is |
|---|---|
| $A3F7 | a test screen. Select+Start restarts the game, Start+Up opens a colour editor ($A28A) |
| $A44E | a number picker that jumps to the screens and rides of the game |

### Reset

CONTINUE appears on the title only while `$0102`/`$0103` hold "5S", which $876C writes during the game. Reset overwrites `$0102` ($C0AF), so CONTINUE is gone after
Reset. This is the normal continue, not a trick.
