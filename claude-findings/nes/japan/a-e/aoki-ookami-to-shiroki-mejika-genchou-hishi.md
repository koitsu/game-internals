# Aoki Ookami to Shiroki Mejika - Genchou Hishi (J)

Aoki Ookami to Shiroki Mejika - Genchou Hishi (Japan).nes

- MD5: 38513ae019e295ad63d838426d1f6527
- SHA1: d791842d6467b429449781e06f97c91b61e8af11
- SHA256: 0869c82467f00daa0d6fea48406bb41818ae42b06273409fdee214609ccb60ee

## Secrets

None found. The whole program of the game was decoded, and every place that uses the buttons was looked at. Nothing was tried in the emulator.

## Technical details

The script language of this game is explained in [koei/README-script.md](../../koei/README-script.md). `claude-findings/nes/koei/koei.py` decodes all its 1325 routines.

Mapper 5, 32x16K PRG, 32x8K CHR. NMI $F60C, RESET $F500, IRQ $FE9C.

Status: **every button check was read in the decoded program; no secret found.** Nothing was run.

Buttons: `$95`/`$96` held ($F9B4). Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### How it was read

The game is Koei bytecode. A function begins with `jsr $DE22` and its frame size; the dispatcher is at $DE66 with the handlers at $E637 and $E737. It is the same language as in Bandit Kings, and `claude-findings/nes/koei/koei.py` reads it. 1325 functions were decoded.

The program gets the buttons only through system call 17 ($FC9D, `lda $95,x`). It is used in these helpers: $C51C, $C54C, $C57A and $CE5D in the last bank, and $8CB8 in bank 24. All their callers were read, also those of $CEB2, which waits with a blinking cursor.

### Result

Every caller tests single buttons, any button, or a direction and its diagonals (bank 27). There is no list of buttons, no counter of presses, no test of the buttons at the start of the program ($C0EE), and no text that a name is compared with. Controller 2 does the same as controller 1 in most menus.

### Leftovers

These are in bank 7 and have no caller:

- $9147: a screen that goes through pictures or tiles by three numbers. A and B go on in larger steps, any other button in small ones.
- $91AF: a screen where Up and Down choose a number from 0 to 32 and Left and Right one from 0 to 99, any other button starts something with them, and B leaves.
- $90F7: a search for one text inside another.
