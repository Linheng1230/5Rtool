"""Use a fresh loopback origin for deterministic local UI QA; no user profile changes."""
import os,sys,subprocess,threading
from native_preview_server import handler,ThreadingHTTPServer,ROOT
allowed={"qa_class_context.py","qa_native_restored_tools.py","qa_foundry_reuse.py","qa_shared_glossary.py","qa_native_cards.py","audit_native_tools.py","qa_class_diagnostic.py"}
scripts=sys.argv[1:] or ["qa_class_context.py"]
assert set(scripts)<=allowed
server=ThreadingHTTPServer(("127.0.0.1",0),handler("5R_2024"))
thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
env=dict(os.environ,FIVER_QA_BASE=f"http://127.0.0.1:{server.server_port}/")
try:
 for name in scripts:
  result=subprocess.run([sys.executable,str(ROOT/name)],cwd=ROOT,env=env)
  if result.returncode:raise SystemExit(result.returncode)
finally:
 server.shutdown();server.server_close();thread.join()
