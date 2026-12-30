# Low G Man - The Low Gravity Man (U)

Low G Man - The Low Gravity Man (USA).nes

- MD5: 2a4c0142c05c16026fcfddc0aa6a103b
- SHA1: 5cad227f8ec5b3b7467fd08c9dcc6ec3afc92c44
- SHA256: 17fce06c21788fd602eb295b46a12d370316200508ec1c0e9ee196d382ebf6ee

## Secrets

### How to enter a password

1. On the title screen choose PASSWORD.
2. **Left** and **Right** turn the wheel, **A** picks a letter, **B** erases, **Start** enters.

Below, a heart is written as `*`. It comes right after z.

### Special passwords

| Password | What you get |
|---|---|
| **shot** | first stage with all five weapons and 99 on every ammunition counter |
| **lobb** | first stage with 9 lives instead of 3 |
| **song** | sound test: **A** plays, **B** stops, **Reset** leaves |
| **`kid*`** | the ending of the first round |
| **`say*`** | the ending of the second round |
| **`yes*`** | the ending of the third round |

Confirmed: tried in the emulator.

### Stage passwords

Stage 0 is the first stage. Stages 15 to 19 are side stages.

| Password | Stage | Password | Stage | Password | Stage |
|---|---|---|---|---|---|
| matt | 1 | malz | 7 | bill | 13 |
| hnry | 2 | hisa | 8 | ishi | 14 |
| mich | 3 | etsu | 9 | aman | 15 |
| danm | 4 | isac | 10 | ino* | 16 |
| jimg | 5 | kuni | 11 | shio | 17 |
| elle | 6 | kawa | 12 | naka | 18 |
| | | | | gata | 19 |

For the second and third round:

| Stage | Second round | Third round |
|---|---|---|
| 0 | teru | maru |
| 3 | mie* | sima |
| 6 | kado | higu |
| 10 | same | ogaw |
| 13 | irie | iizu |

Confirmed: tried in the emulator. All 29 were tried.

### Leftover

A code with Select on the password screen is still in the game, but it does nothing.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F4B1, RESET $F400, IRQ $F949.

Status: **from code; the special passwords were run in MesenCE: shot, lobb, song and the ending ones.**

Pad routine: $F6C4, controller 1 only. `$16` new.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: special passwords

On the title screen choose PASSWORD. The password has four characters. The wheel holds a to z, then one symbol, then a blank.
Left / Right turn it, A picks, B erases, Start enters. Below, `*` is the symbol that comes right after z: a **heart**.

The game keeps a plain list of 36 passwords at $F153 and compares all of them ($F06D). Three do something no ordinary password does:

| Password | Effect | Code |
|---|---|---|
| **shot** | first stage with all five weapons and 99 on every ammunition counter | $F11A |
| **lobb** | first stage with 9 in the lives counter instead of 3 | $F0E1 |
| **song** | sound test | $EC78 |

Seen in MesenCE: with `shot` the status bar shows 99 in the first stage; with `lobb` it shows P=8, one less than the counter; `song` opens
a SOUND TEST screen with BGM and EFT.

In the sound test, A plays and B stops. It never exits, so press Reset to leave.

Three more jump straight to an ending (stage value $FF, which goes to $D76D):

| Password | Ending of |
|---|---|
| **kid*** | the first round |
| **say*** | the second round |
| **yes*** | the third round |

After the ending the game starts again at the first stage.

Seen in MesenCE: all three go to the ending text "It was a hard won fight".

### All other passwords

Stage numbers are the internal ones, counted from 0. Stages 0 to 14 follow each other. 15 to 19 are side stages that lead back
to 3, 3, 6, 10 and 10.

Four blanks also count as a password and start at stage 0.

### Leftover that cannot be used

On the password screen, Select counts a hidden number (`$7E`) from 0 to 2 ($F01E). The code after $F0F3 would have read it: any
value toggled a bit in `$0774`, and the value 2 gave 3 of each weapon and 50 of each ammunition. In this version $F0EF returns before
reaching it, so pressing Select does nothing.

### Other checks

| Where | Buttons | What for |
|---|---|---|
| $DFC5 | Start, Select | title menu |
| $E10B, $E191 | A, Left, Right | weapon choice |
| $D31D | Select | in play |
| bank 4 $921E | A, Start | ending screen |

### Reset

RAM is cleared and no button is read.

Seen in MesenCE (26 December 2026): all 29 stage passwords were typed. Each gives its stage in `$65` ($00-$13) and the round in `$EA` (0, 1 or 2), and play begins. The made-up word abcd is not accepted and the password screen stays.
