# Tatakae! Chou Robot Seimeitai Transformers - Convoy no Nazo (J)

Tatakae! Chou Robot Seimeitai Transformers - Convoy no Nazo (Japan).nes

- MD5: df8f2a2626eff8848dc3ed1d941388d4
- SHA1: 2c7c3e50725c8f9689ff29685e9244fe9b4f8c14
- SHA256: 4bcb5983ac666ff20051555c0a49d912705042abf68d278108847659e1bae9db

## Secrets

### Continue

While GAME OVER is on the screen press exactly **A + B + Start** together. The game goes on with three more lives.

Confirmed in the emulator in stage 1: the screen came back with 2 in reserve.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $836C, RESET $8100, IRQ $840A.

Status: **read in the code; tried in MesenCE.**

`$F2`/`$F3` as read, `$F4` held. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

Bank 1 $D3B4, the loop of GAME OVER: `$F4` = $0B puts $FF in `$55`; bank 0 $82C3 then sets the lives `$69` = 2 and goes on.

### Test notes

`$55` = FF, then "STAGE 1, 1 PLAYER x 02".
