# Mike Tyson's Punch-Out!! (U) (PRG1)

Mike Tyson's Punch-Out!! (Japan, USA) (En) (Rev 1).nes

- MD5: 2e3d646eecbcdb6e7da3d0a6edfb325b
- SHA1: 61c3a89eef9dd09790d22a897ae876ceeec944a3
- SHA256: e1e7ea03309e370240e90ad80815b484e1c537107d8620e2479f8169cf237c8f

Mike Tyson's Punch-Out!! (Japan, USA) (En).nes

- MD5: fbd32719ea0917f37cf059c02c87b662
- SHA1: afe3a325657bd9a19612ac064847137d9258d2a4
- SHA256: 11b01730bc88173fd20a54bf327ff3a9db9a29e7a53c638359bbb30aac16a929

## Secrets

### Special pass keys

1. In the title menu choose "continue".
2. Enter one of these numbers. For the last digit the button is important:

| Number | Confirm the last digit with | What you get |
|---|---|---|
| **007 373 5963** | **A** or **Start** | the fight against Mike Tyson, at once |
| **135 792 4680** | hold **Select** and press **A + B** together | ANOTHER WORLD CIRCUIT, a second circuit |
| **106 113 0120** | hold **Select** and press **A + B** together | the names of the makers |

A and B must be pressed in exactly the same moment, while Select is already held. If the game says the number is wrong, just try again.

Confirmed: tried in the emulator.

Three more numbers only give a busy signal and then the menu again: **075 541 6113**, **800 422 2602** and **206 882 2040** (all tried in the emulator).

All numbers are the same in both versions of the game.

## Technical details

Mapper 9, 8x16K PRG, 16x8K CHR. NMI $A008, RESET $A000, IRQ $A000.

Status: **from code; all six numbers were run in MesenCE.**

Pad routine: $AF8D and $AFBD. `$D0` / `$D1` controllers 1 and 2 held. Each button group has a "new" flag in bit 7: `$D3` D-pad, `$D5` A, `$D7` B, `$D9` Start,
`$DB` Select.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: special pass keys

Choose "continue" and enter one of these numbers. They are stored in the ROM as a list (8K bank 7, $8DA2).

| Number | Buttons for the last digit | Effect |
|---|---|---|
| **007 373 5963** | A or Start | go straight to THE DREAM FIGHT against Mike Tyson (opponent number $0D) |
| **135 792 4680** | hold **Select**, press **A and B together** | ANOTHER WORLD CIRCUIT, a second circuit (`$013E` = 1, scene 4) |
| **106 113 0120** | hold **Select**, press **A and B together** | the staff credits (scene 7) |
| **075 541 6113** | A or Start | busy signal, then back to the menu |
| **800 422 2602** | A or Start | busy signal, then back to the menu |
| **206 882 2040** | A or Start | busy signal, then back to the menu |

Seen in MesenCE: the first three work as written. The second circuit begins with Little Mac ranked #9 against King Hippo at #8. 075 541 6113 stays on
screen for a few seconds, then the menu comes back; the sound was not checked. 800 422 2602 and 206 882 2040 do the same.

**About the buttons.** In MesenCE, holding Select first and then pressing A and B in the same frame worked at the first try.
 The check at $8DDE wants the new-press flags of Select and of A or B. The pass key screen uses up the flag of the button that confirms the digit,
so one of the two must be left over: A and B have to arrive in the same frame, with Select already down. If it does not work, the timing was probably off by a
frame; the number is then treated as wrong and you can try again.

How it works: after the tenth digit, $A443 first tests the number as a normal pass key ($8EC1). If that fails, $A42D compares it with the list, in the
order: the three busy numbers, 135 792 4680, 106 113 0120, 007 373 5963.

### Other checks

| Where | Buttons | What for |
|---|---|---|
| $A354 to $A3E5 | all | title menu and pass key |
| $A75B, $A8AF, $AD90 | Start | pause, go on between rounds |
| $AFEF | Select | ignored during a fight |
| 16K bank 5 $A13E to $A44D | D-pad, A, B, Start | fight |
| $B462 | A, B alternately | get up again |

### Leftover: moving pictures with controller 2

At $C3DA there is code that lets controller 2 move an object (`$B0` with Left and Right, `$B1` with Up and Down) and step through its pictures with A and B.
The fight loop still calls it ($A6A5), but the call goes to $C3D9, which is a single `rts`. It was switched off that way and does nothing.

### Reset

The reset code compares 16 bytes at `$0160` with a pattern to tell Reset from power-on, and keeps the pass key and records. No button is read.

### Version: PRG0

Same result, with the same pass keys. Only 653 bytes differ, and all uses of the button variables are the same.
