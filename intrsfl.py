import os
import sys

def init_tttresults_file():
    if sys.platform == "win32":
        base_dir = os.getenv("LOCALAPPDATA", os.path.expanduser("~"))
    elif sys.platform == "darwin":
        base_dir = os.path.expanduser("~/Library/Application Support")
    else:
        base_dir = os.path.expanduser("~/.local/share")

    app_dir = os.path.join(base_dir, "TTT_AI")
    os.makedirs(app_dir, exist_ok=True)
    os.chdir(app_dir)

    if not os.path.exists("tictactoe_results.txt"):
        with open("tictactoe_results.txt", "w", encoding="utf-8") as f:
            f.write("AI_WIN-0\nHM_WIN-0\nAH_move-0\n")
