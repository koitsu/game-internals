# Smash Ping Pong (J) (disk)

Smash Ping Pong (Japan).fds

- MD5: 0083fc04538c34d3f6be4005d369e121
- SHA1: 08a79eaafa7498721982cedf56db6584324c0d92
- SHA256: 1e2bba380f1aca3167a4066136b9ebf15ee35e3d0c0914187ef333c38e777428

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 1 side. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $6489. Buttons in `$09`, `$05`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
