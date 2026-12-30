# Advanced Dungeons & Dragons - Pool of Radiance (U)

Advanced Dungeons & Dragons - Pool of Radiance (USA).nes

- MD5: 9f631383a5e77896d8d8a2f51a391665
- SHA1: 09fc067674425a4e06fee42686f477d136cc75b9
- SHA256: 8fb52b656796a77a768c16c5d08b5860a3e0b0a62c1d1e71f5809bd4a62ff18b

## Secrets

No secret that you can use was found.

The game has a hidden button check for the map command **Area**: hold **Select** and press **A** on it, and the map opens even in places that forbid it. But in those places the command is missing from the menu, so you can never do it in a normal game. It worked in the emulator only after the game's memory was changed.

### Useful in combat

If you gave a fighter to the computer with **Auto**, hold **B** when it is that fighter's turn: you take control back. This is a normal function, but easy to miss.

Confirmed in the emulator: a wizard that was set to Auto got its menu back.

### Leftover: win every battle

The makers had a test function: hold **Select** in combat, and all enemies die at once. You win the battle and get the experience and the money.

You cannot use it in a normal game. It needs a switch in the memory that the game only ever turns off.

Confirmed in the emulator, with the switch turned on by hand. Without it Select does nothing.

## Technical details

Mapper 4, 32x16K PRG, 16x8K CHR. NMI $F5EE, RESET $F5AC, IRQ $D85E.

Status: **from code; the map check was run in MesenCE.**

Pad routine: the controllers are read at bank 31 $F6E7. new `$19`, held `$1A` (pad 1); `$1B`/`$1C` (pad 2).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: a button check for the map that can not be used

The command **Area** in the menu opens a map of the district. Some places forbid it (`$760D` not 0).
The program lets you open the map there anyway if you **hold Select and press A** on the command. But in those places **Area is missing from the menu**, so there is
nothing to press A on. In a normal game the buttons have no use. It was probably a help for the developers from before the command was hidden.

The check is at file bank 29 $AC7F (mapped at $8C7F when it runs):

```
AC7F  lda $1A / cmp #$A0 / beq $AC8E     ; exactly A + Select held: skip the check
AC85  lda $760D / beq $AC8E              ; 0 = the map is allowed here
AC8A  lda #$01 / sta $78                 ; forbidden: the change below always ends in the 3D view
AC8E  $78 = $78 eor 1                    ; 1 = map, 0 = 3D view
```

$A98A (same bank) chooses the commands from `$75F8` and `$760D`: the last bit of `$073F` is Area, and it is 0 when `$760D` is 1.

Seen in MesenCE, in the city of Phlan, with `$760D` written by hand:

| `$760D` | Buttons | Result |
|---|---|---|
| 0 | A on Area | the map opens |
| 1 before the menu is opened | - | Area is not in the menu |
| 1 while the cursor is already on Area | A | the 3D view stays |
| 1 while the cursor is already on Area | Select + A | the map opens |

### Other checks

| Where | Buttons | What they do |
|---|---|---|
| combat, bank 26 $811F-$815B | hold Select, only if `$4F` is not 0 | all fighters on the side of the enemies (bit 6 of `$710C`) get the state $83 (dead). The only write to `$4F` in the game is the 0 at bank 28 $A12E, when you leave the intro |
| combat, bank 26 $822D | hold B on the turn of a fighter that the computer plays | clears bit 7 of `$710C`: you take control back |

### Reset

RAM $0000-$07FF is cleared, no reset trick.

Seen in MesenCE (26 December 2026), in a battle with orcs outside Phlan: after Auto the wizard Goldleaf attacked by itself; with B held its menu came back. With `$4F` kept at 1 by hand and Select held, the orcs disappeared, "Continue battle?" came, and then 70 experience and 11 gold. With `$4F` = 0 Select did nothing.
