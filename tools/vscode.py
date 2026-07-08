import subprocess


def open_vscode():

    try:
        subprocess.Popen("code")
        return "VS Code Opened"

    except Exception:
        raise FileNotFoundError(
            "VS Code command not found. Install VS Code and enable 'code' command."
        )