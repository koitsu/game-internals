"""The test machine: runs a script of our own in a Koei game in MesenCE and logs memory. Used by koeisys.py and koeilibtest.py (koeibench.py only uses emulate).

  s = S('Suikoden'); s.sys(6, 0, 0x41, 0x55); s.mark('screen filled', (NT, 0, 4)); R = run(s, 'name')       R[1] = (pictures since the last mark, ['41414141'])
How: when the game starts its first script (the first time the interpreter runs after Reset), the return address on the 6502 stack is changed
to our script in cartridge RAM. Nothing in the ROM is changed. s.data is copied to $7000. Each mark is a write to $7FF0, at which the Lua part logs memory.
Besides memory, a mark can look at ('SHOT', 0, 0) = a picture, work/koei/NAME-N.png, or set ('PAD', buttons of controller 1, B on controller 2).
"""
import sys, os, subprocess, glob, contextlib, threading
from koei import Rom
NT = 'nesNametableRam'; C = 'nesMemory'; PPU = 'nesPpuMemory'; PAL = 'nesPaletteRam'; OAM = 'nesSpriteRam'
def w(v): return bytes([v & 255, v >> 8 & 255])

class S:
    """a script in the making. org, room: where it lies and how long it can be; call = the game's system call"""
    org, room = 0x7800, 0x7e0
    def __init__(s, rom='Suikoden', call=0xee39):
        s.R = Rom(rom); s.syscall = call; s.c = bytearray(); s.data = bytearray(256); s.n = 0; s.names = {}; s.looks = {}; s.want = {}; s.done = set()
        s.before = s.after = ''      # Lua at the start of the script, before and after it is copied to memory
    def sys(s, no, *a):
        s.done.add(no)
        for v in reversed(a): s.c += b'\x8e' + w(v)
        s.c += b'\x8e' + w(no) + b'\xe9' + w(s.syscall) + bytes([2 * len(a) + 2])
    def call(s, addr, *a):
        for v in reversed(a): s.c += b'\x8e' + w(v)
        s.c += b'\xe9' + w(addr) + bytes([2 * len(a)])
    def store(s, a): s.c += b'\xa8' + w(a)
    def get(s, no, at, *a): s.sys(no, *a); s.store(at)
    def poke(s, a, data):
        for i, b in enumerate(data): s.c += b'\x8a' + w(b) + b'\xa9' + w(a + i)
    def mark(s, name, *looks):
        """looks: (memory type, address, length)"""
        s.n += 1; s.names[s.n] = name; s.looks[s.n] = looks; s.c += b'\x8a' + w(s.n) + b'\xa9' + w(0x7ff0)
    def expect(s, name, want, *looks):
        """want: hex digits of all looks together, `.` = not compared, `|` = or"""
        s.mark(name, *looks); s.want[s.n] = want.replace(' ', '')
    def wait(s, n=2):
        for _ in range(n): s.sys(14)
    def frames(s, n):
        """wait n pictures: a loop with the variable v-2"""
        s.c += b'\x8a' + w(n) + b'\x2b'; top = s.org + 5 + len(s.c); s.sys(14); s.c += b'\x0b\xd1\x2b\xd7' + w(top)

LUA = r'''
M = emu.memType.nesMemory            -- not local: BEFORE and AFTER use it too
local function wr(t, a, m) for i, b in ipairs(t) do emu.write(a + i - 1, b, m) end end
local frame, t0, hits, began = 0, 0, 0, false
local PAD = {{}, {}}
emu.addMemoryCallback(function() began = false end, emu.callbackType.exec, RESET, RESET)
emu.addMemoryCallback(function()
  if began then return end
  began = true; hits = hits + 1
  BEFORE()
  wr(SCRIPT, ORG, M); wr(DATA, 0x7000, M)
  local sp = emu.getState()["cpu.sp"]
  emu.write(0x100 + ((sp + 1) & 255), (ORG + 2) & 255, M); emu.write(0x100 + ((sp + 2) & 255), (ORG + 2) >> 8, M)
  AFTER()
  if hits > 1 then print("MARK 999 " .. frame) else print("START " .. frame) end      -- last: a Lua error above is silent, and then START is missing
end, emu.callbackType.exec, INTERP, INTERP)
emu.addMemoryCallback(function(a, v)
  local o = ""
  for _, q in ipairs(LOOK[v] or {}) do
    if q[1] == "SHOT" then print("PNG " .. v .. " " .. (emu.takeScreenshot():gsub(".", function(c) return string.format("%02x", c:byte()) end)))
    elseif q[1] == "PAD" then PAD = {{a = q[2] & 1 == 1, up = q[2] & 16 == 16}, {b = q[3] == 1}}
    else
      local h = {} for i = 0, q[3] - 1 do h[#h + 1] = string.format("%02x", emu.read(q[2] + i, emu.memType[q[1]])) end
      o = o .. " " .. table.concat(h)
    end
  end
  print("MARK " .. v .. " " .. (frame - t0) .. o); t0 = frame
  if v == LAST then emu.stop(0) end
end, emu.callbackType.write, 0x7FF0, 0x7FF0)
emu.addEventCallback(function()
  frame = frame + 1
  if frame > LIMIT then
    print(string.format("TIMEOUT pc %04X, place in the script %02X%02X", emu.getState()["cpu.pc"], emu.read(7, M), emu.read(6, M))); emu.stop(0)
  end
end, emu.eventType.endFrame)
emu.addEventCallback(function() emu.setInput(PAD[1], 0, 0); emu.setInput(PAD[2], 0, 1) end, emu.eventType.inputPolled)
'''
def emulate(lua, rom, tag, timeout=50, keep=False):
    """runs MesenCE with the Lua text until it stops; the answer has .stdout"""
    os.makedirs('work/koei', exist_ok=True); p = os.path.abspath(f'work/koei/_{tag}.lua')
    with open(p, 'w') as f: f.write(lua)
    try: return subprocess.run([os.path.abspath('tools/mesen/Mesen.exe'), '--testRunner', f'--timeout={timeout}', '--nes.port2.type=NesController', p, os.path.abspath(rom)], cwd='tools/mesen', capture_output=True, text=True, creationflags=0x08000000)
    finally:
        if not keep: os.remove(p)
def table(b): return '{' + ','.join(map(str, b)) + '}'
def run(s, tag, extra='', limit=3000):
    """{number of the mark: (pictures since the last one, [hex of each look])}; 'writes': lines that `extra` prints with W; 999: started again; 'end': the script did not end, and where"""
    d = s.R.d; I = s.R.interp
    body = b'\x20' + w(I) + w(-40) + bytes(s.c) + b'\xd6' + w(s.org + 5 + len(s.c)); assert len(body) < s.room, (tag, len(body))
    look = '{' + ','.join('[%d]={%s}' % (k, ','.join('{"%s",%d,%d}' % q for q in v)) for k, v in s.looks.items()) + '}'
    q = emulate(f'INTERP={I}\nRESET={s.R.w(len(d) - 4)}\nORG={s.org}\nSCRIPT={table(body)}\nDATA={table(s.data)}\nLOOK={look}\nLAST={s.n}\nLIMIT={limit}\n'
                f'function BEFORE() {s.before} end\nfunction AFTER() {s.after} end\n' + LUA + extra, s.R.file, tag)
    R = {'writes': []}; started = False
    for l in q.stdout.splitlines():
        if l.startswith('MARK'): _, n, f, *h = l.split(' '); R.setdefault(int(n), (int(f), h))
        elif l.startswith('START'): started = True
        elif l.startswith('W '): R['writes'].append(l[2:])
        elif l.startswith('TIMEOUT'): R['end'] = l
        elif l.startswith('PNG'): _, n, h = l.split(' '); open(f'work/koei/{tag}-{n}.png', 'wb').write(bytes.fromhex(h))
    if not started: print(tag, 'no output from MesenCE (a Lua error is silent)')
    return R
def show(s, R, out):
    """one line for each mark"""
    for n, name in s.names.items(): out.append(f'{n:2} {name}: ' + (f'[{R[n][0]} frames] ' + ' | '.join(R[n][1]) if n in R else 'NOT REACHED'))
    if 999 in R: out.append('   the game was started again from Reset, frame %d' % R[999][0])
    if 'end' in R: out.append('   the script did not come to its end')
def compare(s, R):
    """(name, right or wrong, got, wanted) for each mark made with `expect`"""
    for n, want in s.want.items():
        got = ''.join(R[n][1]) if n in R else None
        yield s.names[n], got is not None and any(len(v) <= len(got) and all(x in ('.', y) for x, y in zip(v, got)) for v in want.split('|')), got, want
def parallel(jobs, n=3):
    """runs the functions, n at a time; waits for all. An error in one of them stops the script at the end: no test may get lost in silence"""
    slots = threading.Semaphore(n); bad = []
    def go(f):
        with slots:
            try: f()
            except BaseException as e: bad.append(e)
    th = [threading.Thread(target=go, args=(f,)) for f in jobs]
    for t in th: t.start()
    for t in th: t.join()
    if bad: raise bad[0]
@contextlib.contextmanager
def keep_saves():
    """puts the saved games of the emulator back afterwards: the tests write into the battery memory"""
    find = lambda: glob.glob('tools/mesen/**/*.sav', recursive=True); saves = {p: open(p, 'rb').read() for p in find()}
    try: yield
    finally:
        for p in find():
            if p not in saves: os.remove(p)
        for p, b in saves.items():
            if not os.path.exists(p) or open(p, 'rb').read() != b:
                with open(p, 'wb') as f: f.write(b)
