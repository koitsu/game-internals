# Dragon Quest II - Akuryou no Kamigami (J)

Dragon Quest II - Akuryou no Kamigami (Japan).nes

- MD5: 604ebaf033b95464c1db931844f48aa9
- SHA1: aed5ea59ceb93d0bc7ef6acdaa0a223145e3f81f
- SHA256: e646a9e682468f4fd5a33979a917fd7f60864f7b5cc6ad2f4e751b1127f35254

## Secrets

### Choose the names of your two companions

Normally the game chooses the names of the prince of Samaltoria and the princess of Moonbrooke. With this trick you can type them yourself.

1. Enter the name of the hero, or a password.
2. On おわり (end) press **A + Select + Start** all together and keep them held until the next name screen appears. Do not press A first.
3. Type the two names.

Confirmed: tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C000, RESET $C4BB, IRQ $C49D.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $C38C. `$2F` held.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: name the prince's two companions

**Right after you confirm the hero's name, or a password, hold A+Select+Start** (bank 6 $B106; called at $B0FD and $B0EB).

You can then type names for the prince of Samaltoria and the princess of Moonbrooke. Without this the game chooses their names.

### Other checks

I did not find the message speed trick with controller 2 that the American version has.

Seen in MesenCE (26 December 2026): A, Select and Start were pressed together on おわり and held. The screen for typing a name then came again. The check at $B108 saw `$2F` = 0D. When Select and Start were pressed a moment after A, it saw only A and the normal game began. The way through a password was not tried.
