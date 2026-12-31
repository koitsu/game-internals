# Zelda no Densetsu - The Hyrule Fantasy (J) (disk)

Zelda no Densetsu - The Hyrule Fantasy (Japan).fds

- MD5: 5c0785479d5149f18f77d23ddba1df41
- SHA1: 135ac9cbdf3983aa77d7581b26d685d02615d36a
- SHA256: 0bf24b1eed04173a6f4bb3dc6359e67efbc599d16cc1b0a00108dc4a6a19a2b4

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

Famicom Disk System image, 2 sides. No mapper.

Status: **from code.** Nothing was run.

Buttons: `$F8`/`$F9` new, `$FA`/`$FB` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Where the codes are

Name: file 29 $C4BA. Controller 2 on the item screen: file 4 $7612, `lda $FB; and #$88; cmp #$88`.

Both were tried in MesenCE in the [second American version](../../usa/k-o/legend-of-zelda-the.md).

Microphone: file 18 $C0BD, $C165.
