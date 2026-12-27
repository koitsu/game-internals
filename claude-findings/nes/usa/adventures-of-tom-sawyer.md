# Adventures of Tom Sawyer (U)

Adventures of Tom Sawyer (USA).nes

- MD5: 06515a8eebcbb44e663c237804a9d1b5
- SHA1: e0859b414280051ac7b140e79b1efea08c90a05c
- SHA256: 0aaaa22459a2c8d80aae8c696f565c34d2bb63fd18317221f49193deb82a114c

## Secrets

No secret button code that works was found.

A stage select of the developers is still in the game, but it cannot be opened with buttons. It worked in the emulator only after the game itself was changed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $F89F, RESET $FFD0, IRQ $B1D1.

Status: **from code; the cut-off menu was opened in MesenCE by changing the program in memory.**

Pad routine: the controllers are read at bank 7 $E08D. new `$69`/`$6A`, held `$6B`/`$6C`. With `$B7` bit 6 set, controller 2 also works as controller 1.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no working secret codes, but a stage select that is cut off

A **stage select** is still in the cartridge (bank 6), but it cannot be reached with buttons:

- $A19E would look for Up and then Down in the next frame (table $A17F) on the title screen, and then open the menu.
- The routine just before it ends with `rts` at $A19D, and nothing else jumps to $A19E. So the check never runs.

The menu itself ($A1E2, $A203, $A23C) has 8 lines (`$F0`):

| Line | What it does |
|---|---|
| TITLE | go back to the opening |
| NORMAL / POWER UP | change between the two (`$A7` bit 7 and `$0472` bit 4). With POWER UP, enemies in stage 1 can not hurt Tom: the routines in bank 1 (such as $B696) skip the hit |
| STAGE 1 to STAGE 6 | start at that stage |

Up and Down move the cursor and A chooses.

Seen in MesenCE, with `jmp $A19E` written over $A193 in the emulator's memory: Up and Down on the title screen opened the menu, and stages 1, 2 and 6 started. With POWER UP Tom walked
to the right through stage 1 for 18 seconds, past barrels and sailors, without dying. With NORMAL he soon lost a life on the same walk. I did not try POWER UP in the other stages.

### Other checks

Start pauses the game. The menu for two players sets `$B7` to $80.

### Reset

`$0000-$06FF` is always cleared. `$0700-$07CE` is cleared only if the signature at `$07F0-$07FF` (the numbers 0 to 15) is missing ($F846). No reset trick.
