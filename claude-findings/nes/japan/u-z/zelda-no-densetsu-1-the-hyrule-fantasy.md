# Zelda no Densetsu 1 - The Hyrule Fantasy (J)

Zelda no Densetsu 1 - The Hyrule Fantasy (Japan).nes

- MD5: 4e18c72436b5e284ddbd2989c8c8a52d
- SHA1: d37328fc55f2e84b6c2d8208c94281c7c2c08f98
- SHA256: 94524acec59350a0581c151c04c64c3897cfd8025ba33333b0e14d2e4602e29b

## Secrets

### Start with the second quest

Register a new file with the name **ZELDA**. It begins with the second quest.

Not tried in this version. It works in the later American version, and the code is the same.

### Save without dying

On the item screen hold **Up + A** on **controller 2**. The screen with CONTINUE, SAVE and RETRY appears.

Not tried in this version. It works in the later American version, and the code is the same.

### The microphone kills an enemy

Noise in the microphone of controller 2 kills one kind of enemy: blow or shout for a moment while it is on the screen.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $E4F6, RESET $FF40, IRQ $FFF0.

Status: **from code.** Nothing was run.

Buttons: `$F8`/`$F9` new, `$FA`/`$FB` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Where the codes are

Name: bank 2 $A198. Controller 2 on the item screen: bank 5 $80DA, `lda $FB; and #$88; cmp #$88`.

Both were tried in MesenCE in the [second American version](../../usa/k-o/legend-of-zelda-the.md).

Microphone: bank 4 $9BA8 `lda $4016; and #$04` counts changes in `$0518`; at $9C50 20 or more kill the enemy.
