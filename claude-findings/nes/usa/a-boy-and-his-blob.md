# A Boy and His Blob - Trouble on Blobolonia (U)

David Crane's A Boy and His Blob - Trouble on Blobolonia (USA).nes

- MD5: a422addd7ed74cf5b7105dde5faf9b7c
- SHA1: 05987a8a7e237a7da88fcc83ab795a4a9325eeee
- SHA256: 32b1384afcb6ce96a5944bc62d74d4fde322eecd0571e84208e893af0337b358

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 1, PRG 128K, CHR 128K. NMI $C86F, RESET $FFBF (-> $8010), IRQ $C8D2.

Status: **from code, not yet run.**

### Pad routine

`$87CB`. Pad 1 is read twice and both reads must agree. Controller 2 is never read.
Held `$15`; `$14` is the same after masks that switch buttons off in some situations.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.
New presses are worked out separately per button (`$0264`-`$0267`).

### Result: no secret codes found

All uses of `$14` and `$15` test one button, or a group of directions. There is no comparison
with a stored sequence, no hidden combination, no counter of presses, and no password.

| Where | Buttons | Purpose |
|---|---|---|
| $893A | Start | pause |
| $8A7D | Select (+Down for backwards) | change jellybean |
| $88E6 | B | call the blob: a sound, then after 39 frames ($8872) he walks to you, even from closer than he normally would ($99EF) |
| $91F8, $B3A4 | A | throw the selected jellybean, if any are left |
| $8828, $8842, $AFEC, $B00D, $B7E1 | Left/Right | walk |
| $A89D, $A8C4, $A98F, $A9B7, $AA10, $AA42, $B7A2 | Up/Down | ladders, holes and similar |
| $8EAF, $8FA7, $B084, $B09B | Left/Right | leaving and entering certain screens |
| bank 6 $877B, $87AB | B, directions | fire the chosen vitamin (VitaBlaster); the directions held set where it flies |
| $C90F-$C9C0 | Start, Select | title / demo: start, next demo scene |

Neither of the two B entries contains a code.

### Reset

`$8010` clears page 0 and $0200-$07FF (not the stack page). No signature is kept, so Reset cannot be counted. No Reset trick.
