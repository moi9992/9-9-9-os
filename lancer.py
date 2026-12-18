import subprocess
import sys

commandes = [
    [sys.executable, "-m", "pygbag", "--port", "8000", "arcade/snake"],
    [sys.executable, "-m", "pygbag", "--port", "8001", "arcade/pong"],
    [sys.executable, "-m", "http.server", "8080"],
]

processus = [subprocess.Popen(commande) for commande in commandes]

try:
    for p in processus:
        p.wait()
except KeyboardInterrupt:
    for p in processus:
        p.terminate()
