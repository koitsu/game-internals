# The Golf '92 (J)

Golf '92, The (Japan).nes

- MD5: 0d0f84d45140c510bfcab11f65990496
- SHA1: f6939513e5109b6b9da380055307e470a1f13db1
- SHA256: 445b090b16a7c8d4fe89cf8216ff7eaf4b66471b7f2503a2384d9151796470a0

## Secrets

Both are done by holding buttons on controller 1 while pressing **Reset**. Keep holding for about a second.

### The game plays by itself

Hold exactly **A + B + Select + Up + Right**. By the code the game then makes the strokes on its own.

### Skip ahead with Select

Hold exactly **A + B + Select + Down + Left**. By the code **Select** then ends what is going on during the round and goes on with the next part.

Partly confirmed: in the emulator both codes were accepted. What they do comes from the code only.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C05C, RESET $FFD0, IRQ $C0A5.

Status: **read in the code; tried in MesenCE.**

`$08` new, `$0A` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Bank 7 $C04B, once at Reset: `$0A` = $E9 sets `$2A`, $E6 sets `$29`.

- `$2A`: $D76C sets `$B6` = 1; $DEC6 presses A every 64 frames (`$0A` and `$08` = $80) and takes the power from the table at $D703; $D8BD shortens a wait.
- `$29`: $DF1D, with Select new and `$1F` not $C2, leaves the running part ($DF39), or the one with `$1F` = $A8 through $F94C.

### Test notes

`$2A` = 1 and `$29` = 1 after Reset with the buttons.
