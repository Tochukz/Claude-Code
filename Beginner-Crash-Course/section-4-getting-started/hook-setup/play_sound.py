"""Play dragon-studio-bass.mp3 using the operating system's built-in audio player."""

import shutil
import subprocess
import sys
from pathlib import Path

SOUND_FILE = Path(__file__).resolve().parent / "dragon-studio-bass.mp3"


def play(path: Path) -> None:
    if not path.exists():
        sys.exit(f"Sound file not found: {path}")

    if sys.platform == "darwin":
        cmd = ["afplay", str(path)]
    elif sys.platform.startswith("win"):
        # Windows Media Player via PowerShell
        cmd = [
            "powershell", "-c",
            f"$p = New-Object -ComObject WMPlayer.OCX; $p.URL = '{path}'; "
            "$p.controls.play(); while ($p.playState -ne 1) { Start-Sleep -m 100 }",
        ]
    else:
        player = next((p for p in ("ffplay", "mpg123", "paplay") if shutil.which(p)), None)
        if player is None:
            sys.exit("No audio player found. Install ffmpeg or mpg123.")
        cmd = [player, "-nodisp", "-autoexit", str(path)] if player == "ffplay" else [player, str(path)]

    subprocess.run(cmd, check=True)


if __name__ == "__main__":
    play(Path(sys.argv[1]) if len(sys.argv) > 1 else SOUND_FILE)
