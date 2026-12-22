"""The sweep must refuse an occupied port before timing anything. Usage: test_server_guard.py [LLAMA_SERVER]"""
import http.server, socket, sys, threading
from pathlib import Path
import power_sweep as ps
sys.argv[1:], server_exe = ['tokenizer.json'], sys.argv[1:]

old = http.server.ThreadingHTTPServer(('127.0.0.1', 0), http.server.SimpleHTTPRequestHandler)
port = old.server_address[1]
threading.Thread(target=old.serve_forever, daemon=True).start()
ps.SERVERS = [('x', 'x', 0, port, 1)]
ps.subprocess.Popen, popen = (lambda *a, **k: (_ for _ in ()).throw(AssertionError('launched'))), ps.subprocess.Popen
for call in (ps.main, lambda: ps.server('/bin/false', 0, port)):
    try:
        call()
    except RuntimeError as e:
        assert 'already in use' in str(e), e
    else:
        raise SystemExit('an occupied port was accepted')
ps.subprocess.Popen = popen
old.shutdown()
old.server_close()
with socket.socket() as s:
    s.bind(('127.0.0.1', 0))
    free = s.getsockname()[1]
try:
    ps.server('/bin/false', 0, free)
except RuntimeError as e:
    assert 'exited' in str(e), e
else:
    raise SystemExit('a dead server was accepted')
if server_exe:
    p = ps.server(Path(server_exe[0]), 0, free)
    assert ps.owns_port(p.pid, free) and ps.status_kib(p.pid)['VmHWM'] > 0
    ps.stop(p)
    assert not ps.listener_inodes(free), 'the server survived stop()'
print('PASS')
