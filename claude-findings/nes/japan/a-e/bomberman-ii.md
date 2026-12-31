# Bomberman II (J)

Bomberman II (Japan).nes

- MD5: 2ca3ce695e6741a94120a9d07675547f
- SHA1: 6e102a48b790130cc6822ce9d8a0f7ad8b85dd72
- SHA256: 9bc9051b174ec4743df78a3086df6577c55258d705c9c9c451be63152c9badf1

## Secrets

### Special passwords

Choose CONTINUE and enter one of these. They are words here; the American version uses other letters for the same passwords.

| Password | What you get |
|---|---|
| **PCDEFGAB** | sound test |
| **PONEJACK** | plays the bonus stage |
| **PACHINKO** | remote control: your bombs wait until you press **B** |
| **PANICMAN** | remote control, but the bombs also explode by themselves |
| **PBOMBACE** | bombs explode sooner than normal |
| **PBOMBOLD** | bombs explode later than normal |
| **PBOMBMAN** | bombs explode at the normal time again |

Confirmed in the emulator: PCDEFGAB opens the sound test. The others were not tried here; they work in the American version.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $C01D, RESET $C003, IRQ $C0AB.

Status: **from code, compared with the American version.** One password was run in MesenCE.

Pad routine: the controllers are read at bank 7 $C38E. Buttons in `$04C2`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bank 5 $96C6 compares the entry with the seven words at $9703, spelled with the screen's own alphabet at $9609 (`PCKNFOHIGEBADJLM`). In the [American version](../../usa/a-e/bomberman-ii.md) the words are the same, but the screen shows other characters. The effects are read from the American write-up.

Seen in MesenCE (26 December 2026): PCDEFGAB opened BOMBER MAN 2 SOUND ROOM.
