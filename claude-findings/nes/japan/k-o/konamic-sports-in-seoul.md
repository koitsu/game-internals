# Konamic Sports in Seoul (J)

Konamic Sports in Seoul (Japan).nes

- MD5: e7c0362918ad341efccc67707229f2fa
- SHA1: 71eddec990f0fa9d7f4edb9c424ebd8fb381baa0
- SHA256: 406ff9edc9af732c6247a6c203eff601c6eb5c7ee059aa8952f8084df830aa61

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C047, RESET $C001, IRQ $C11E.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: bank 7 $FB60; it reads twice with $CDCB and takes the buttons only if both results are the same. New buttons in `$F5`/`$F6`, held ones in `$F7`/`$F8`. (`$6D`, `$88` and `$89`, named here before, are used for other things.)
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The comparison at bank 3 $A548 is between the state of a thing in the game and a list of end states, not buttons.

The American version is [Track & Field II](../../usa/p-t/track-field-ii.md). The button tests of both were compared: 134 here, 135 there, and nearly all are the same. The few others are choices in menus (here bank 4 $885C and $88E6, bank 6 $814F, $864F and $9C70) and the directions at bank 6 $A289. None of them is a secret.

Every use is ordinary: the sports themselves, the menus, and Start or Select during the demo (bank 7 $C405). Reset looks at no buttons.
