# Nekketsu Koukou Dodgeball-bu (J)

Nekketsu Koukou Dodgeball-bu (Japan).nes

- MD5: 85a7c92a478bf844ceec59ff563497c0
- SHA1: a18badb09635b1d90ec574defc2742fb1d9ca7d3
- SHA256: ab78baadfdd5e590e5bd5b96ee26694be1cab9247826734d6f4bb1802f09efce

## Secrets

### The players hear you

On the game mode menu and on the menu after it, make a noise into the **microphone** of controller 2. A player standing there looks at you, another falls down from the top of the screen or turns round. It is only for fun and changes nothing in the game.

Not tried in this version. It works in Super Dodge Ball, the American version, and the code is the same.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $FF3A, RESET $FFE8, IRQ $EF9E.

Status: **from code.** Nothing was run.

Buttons: held `$F7`/`$F8`, new `$F5`/`$F6`. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Microphone

Bank 3 $B371 (reactions $B4E2, $B524, $B55B) and $B712 ($B777), `lda $4016; and #$04`.

### Leftover

Debug keys at $FBF9 and $FC0C without callers.

The American version is [Super Dodge Ball](../../usa/p-t/super-dodge-ball.md).
