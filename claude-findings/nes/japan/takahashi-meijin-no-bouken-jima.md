# Takahashi Meijin no Bouken-jima (J)

Takahashi Meijin no Bouken-jima (Japan).nes

- MD5: 96c9f88e3f241055b4b4169a89669429
- SHA1: 305e90eb8d051ed28677d95d8970c88b7ada5234
- SHA256: 4bbf30ea40dec2f2cd89ae37140bd6f6475c41ce1ad0bef977744163d35cf6c8

## Secrets

### Continue after game over

1. Go to the end of **area 1, round 1**. There is an invisible egg on the ground, a few steps to the right of the last green moving platform.
2. **Jump up** at that spot and walk on. If you hit the right place, the egg appears.
3. Touch it and take what is in it.
4. After game over, hold any direction of the **d-pad** and press **Start**. You go on in the area you had reached.

This works until you press Reset or switch off.

Confirmed: the egg and the continue were tried in the emulator, one after the other in separate runs. (The way to the end of the round was cut short by hand.)

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $B6A0, RESET $8000, IRQ $B6E8.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 1 $C4D7.

### Result: not checked

Correction: this was the result of the script only. A secret was found later by reading the code; see the end of this file.

The scan did not find where this game keeps the buttons, so nothing can be said about secret codes. The code has to be read by hand.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 0 $8954: "HECTOR"

### Secret: continue

Correction: the button variables were found by hand; `$47` is not 0 when a direction is held.

Bank 0 $ACB3: picking up item type 8 sets `$053D` = $FF. When Start is pressed after game over or on the title and a direction is held ($B006), the code at $806F and $8137 does not clear `$37`/`$38` (area and round). `$053D` is cleared at reset. In which egg item 8 is, was not worked out. "HECTOR" ($8954) is only the mark for a kept high score.

To test: watch `$053D`, `$37` and `$38`. For a quick test set `$053D` to $FF.

Seen in MesenCE (26 December 2026): the item was set by hand (`$053D` = $FF) and the area was set to 3 (`$37` = 2). After game over, on the title, Right + Start went on in area 3. The same without the item began in area 1. The place of the item is still unknown.

### Where the egg is (26 December 2026)

Item 8 comes only from object type $1A (handler up to $AB31, init $AD2F). It is invisible and lies on the ground. When the hero touches it while he moves up (`$05D4` negative), a flag is set, and as soon as he no longer touches it, it becomes an egg (type $1C). $AD2F leaves it out when `$053D` is already set. The object lists (32 rounds x 3 lists, pointers at $F0D0, packed bits: 6 for the type, 8 more from type $38 up, 8 more from $3E up, then the distance) were unpacked: type $1A is there **once**, area 1 round 1, x = 7968. The American version has it at the same place.

Seen in MesenCE: round 1-1, scroll position set near the end by hand (`$3A` = $1E). A jump at the spot made the egg appear ($AB27); walking into it ran $ACB3 and `$053D` became $FF without any change by hand. Jumps 20 or 30 pixels before it did nothing.
