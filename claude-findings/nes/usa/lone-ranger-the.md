# Lone Ranger, The (U)

Lone Ranger, The (USA).nes

- MD5: f23b1f767ef878688e6fc05969e8bc01
- SHA1: 08940c5a8c0c593c7ec008660e1eb64a5f68206b
- SHA256: c5e6f21e35768306e930b8c7383f09fedc3190411b34faad4fd99152a9ca6b7b

## Secrets

### Area select and full supplies

1. On the password screen enter **0810783032512** and choose the end of the entry.
2. The game answers "GO AHEAD!" and asks for ZAPPER or CONTROLLER.
3. On the screen AREA SELECT choose area 1 to 8 with **Up** and **Down**. Press **A** or **B** to begin.

You have 9999 in money, 50 of both special bullets and 10 sticks of dynamite. That is the most the game lets you carry.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $F1AF, RESET $F151.

Status: **from code; the password and the area select were run in MesenCE.**

Pad routine: $F282, controller 1 only. `$42` held, `$40` and `$F8` new.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: password for area select and full supplies

On the password screen, enter

**0 8 1 0 7 8 3 0 3 2 5 1 2**

and choose the end of the entry. Only the first 13 of the 16 places are compared, so the last three do not matter.
Ordinary passwords contain no digits, so this one cannot come up by accident.

The check is at bank 2 $9EA5 and runs before the ordinary password check. The list is at $9E8D: positions on the on-screen
keyboard, which I turned into characters with the table at $A227.

It does two things:

1. It loads this state (`$50` to `$59`): money 9999, 50 and 50 of the two kinds of special bullet, 10 sticks of dynamite, and area 1. These are the most the game lets you carry.
2. It sets `$3E` to 0. This switches on an **area select** that is normally skipped (bank 8 $AE30): **Up / Down** choose
   area 1 to 8, **A or B** begins.

Seen in MesenCE: the game answers "GO AHEAD!", asks for ZAPPER or CONTROLLER, and then shows AREA SELECT with the number 1. `$50`-`$59` hold
the values above. On the map, Select goes through fist, the two kinds of bullet (50 each) and the third item: two sticks with
burning fuses and the number 10, so dynamite.

### Passwords

16 characters from 18 letters (B D G H J K L M N P Q R T V W X Y Z), with four check values ($9F1D to $9F44). The list of special
passwords has just the one entry above.

### Other checks

| Where | Buttons | What it does |
|---|---|---|
| Bank 3 $82F1 | Select, Up, Down, Start | title |
| Bank 8 $8733 | Select | change weapon |
| Bank 8 $ADB6 | Start | pause |
| Bank 3 $9801 and others | light gun in port 2 | the shooting scenes |

### Reset

The RAM is cleared. No button check and no Reset counter.
