"""Install the shared toolset locally and run offline checks."""

import shutil
import subprocess
import sys
import venv
from pathlib import Path

root = Path(__file__).resolve().parent
env = root / ".venv"
python = env / ("Scripts/python.exe" if sys.platform == "win32" else "bin/python")


def run(*args):
    subprocess.run(args, cwd=root, check=True)


def main():
    if sys.version_info[:2] != (3, 12):
        sys.exit("请使用 Python 3.12 运行安装脚本。")
    if env.exists() and not (env / "pyvenv.cfg").is_file():
        sys.exit("目录 .venv 已存在且不是虚拟环境，请先检查。")
    uv = shutil.which("uv")
    if not python.exists():
        venv.create(env, with_pip=not uv)
    run(python, "-c", "import sys; assert sys.version_info[:2] == (3,12)")
    if uv:
        run(uv, "pip", "install", "--python", python, "-r", "requirements.txt")
        run(uv, "pip", "check", "--python", python)
    else:
        run(python, "-m", "ensurepip")
        run(python, "-m", "pip", "install", "-r", "requirements.txt")
        run(python, "-m", "pip", "check")
    run(
        python,
        "-m",
        "ruff",
        "check",
        "install.py",
        "test_tools.py",
        "turnover.py",
        "fetch_daily.py",
        "media_info.py",
    )
    run(python, "-m", "pytest", "-q", "test_tools.py")
    print("共享工具已就绪，解释器路径为", python)


if __name__ == "__main__":
    main()
