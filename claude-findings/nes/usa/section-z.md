# Section-Z (U)

Section-Z (USA).nes

- MD5: c9de9d43788f756291ed4ea5b69600c3
- SHA1: 575b6e162d382bb529a05e035b7b1b6dee3a19c6
- SHA256: e27c8c66e20cc744c400be814ba51925546a644b7b61efde50e2f35783bc8d8c

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

A stage select on controller 2 and a memory viewer of the developers are left in the game, but neither can be opened.

## Technical details

Mapper 2, 8x16K PRG, CHR RAM. NMI $C45F, RESET $C403, IRQ $C518.
Status: **from code, not yet run.**

Pad routine: bank 7 $E9EB/$FE31. New presses in $F5/$F6, held buttons in $F7/$F8 (controller 1/2).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

### Leftover: stage select on controller 2

$D0E5 is a complete debug menu on controller 2: B changes $5E (0-2), Up and Down change the room $5F (0-19), Right starts there. It prints both numbers on the screen. **Nothing calls it**, so it cannot be opened.

### Leftover: memory viewer

$D027/$D031 shows memory addresses on the screen and waits for Up on controller 2. Nothing calls this either.

### Leftover: Famicom Disk System code

Bank 7 around $EA1A-$EEC9 matches the shape of the disk system's own BIOS. It includes a check for Select + Start held ($EEBB). Nothing in the game jumps to that check.

### Other checks

| Where | What |
|---|---|
| $D22C | Select on the title: start or continue |
| Bank 2 $86C9 | Start on the title |
| $D376 | Start pauses |
| Bank 6 $98FE | Select and Right on the pause screen pick a weapon |

### Reset

No reset counter and no reset trick found.
