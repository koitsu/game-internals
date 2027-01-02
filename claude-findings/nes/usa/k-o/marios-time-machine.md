# Mario's Time Machine (U)

Mario's Time Machine (USA).nes

- MD5: 23554b2afb29e6883bfc0e21fd37270c
- SHA1: 1628f1ce80c1c118feb77cca71b69cdc54ce233f
- SHA256: 2963af6d5d794b37e140691701d30c5b39fc98bc94d35e8aee8dacbda9e7199f

## Secrets

### Mario can carry shells

1. Travel to any place in the past.
2. Stand on top of the green **pipe** of the time machine.
3. Hold **B + Select + Up + Left** together for a moment, and no other button. Nothing shows that it worked.

From now on Mario can carry things as in Super Mario Bros. 3:

- Jump on a Koopa so that its shell lies still.
- Hold **B** and touch the shell: Mario carries it.
- Let go of **B**: he kicks it.
- Hold **Up** when you let go, and the shell flies up (from the code only).

Without the code, Mario always kicks a shell that he touches. It works until you begin a new game or switch off.

Confirmed: tried in the emulator. The place, Mario's position on the pipe and the lying shell were set by hand.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F749, RESET $FAE4, IRQ $F489.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. The passwords were not read for special words.

Pad routine: bank 7 $FAB9. Buttons held in `$0424` (controller 1) and `$0425` (controller 2, used only where any button will do).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Carrying shells

- Bank 0 $B08E, in a place in the past (`$04B2` at least $1A), goes to $B0E9: if Mario's height `$05C4` is $87 (on the pipe) and `$0424` is exactly #$6A, `$1C` = 0. A new game sets `$1C` to $FF (bank 4 $9F98).
- Bank 7 $D968, when Mario touches a lying shell: with `$1C` = 0, B held and nothing in his hands (`$0443`), the number of the shell goes to `$0443`. Otherwise $D992 kicks it.
- Bank 7 $DA16: Up held when he lets go throws it up, only if `$05C4` is at least $50.

Seen in MesenCE (1 January 2027): `$04B2` = $1A by hand when leaving the opening; Mario was put on the pipe with `$05A3` and `$05C4`, and a Koopa was made into a lying shell by hand (`$0478` = $86). The code on the pipe: `$1C` = 0. Three other combinations on the pipe, and the code on the ground: $FF. With the code and B held, `$0443` = 2 and the shell moved with Mario; after letting go it was kicked. Control with the same steps and `$1C` = $FF: kicked at once.
