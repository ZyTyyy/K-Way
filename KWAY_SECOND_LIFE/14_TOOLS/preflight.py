"""Station Windows de travail. Ne modifie pas les préférences Blender."""
from pathlib import Path
import argparse
import ctypes
import shutil
import subprocess
import datetime
import platform
import json
import os
import sys
import winreg

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / "15_CACHE"
BIN = ROOT / "14_TOOLS/local/ffmpeg-9.1-essentials_build/bin"
DEFAULT = Path(os.environ.get("ProgramFiles", "C:/Program Files")) / "Blender Foundation/Blender 5.3/blender.exe"


class Memory(ctypes.Structure):
    _fields_ = [('size', ctypes.c_ulong), ('load', ctypes.c_ulong)] + [
        (k, ctypes.c_ulonglong) for k in ('total', 'free', 'page', 'avail', 'virt', 'vfree', 'ext')]


def read(*cmd):
    try:
        p = subprocess.run(cmd, capture_output=True, timeout=30, check=True, text=True, errors="replace")
        return p.stdout.strip().splitlines()
    except (OSError, subprocess.SubprocessError) as err:
        return ["Indisponible " + str(err)]


def inventory(blender):
    mem = Memory()
    mem.size = ctypes.sizeof(mem)
    if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(mem)):
        raise ctypes.WinError()
    drive = shutil.disk_usage(ROOT)
    with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"HARDWARE\DESCRIPTION\System\CentralProcessor\0") as k:
        cpu = winreg.QueryValueEx(k, 'ProcessorNameString')[0]
    return dict(timestamp=datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
                windows=platform.version(), processor=cpu.strip(), logical=os.cpu_count(),
                memory_MiB=mem.total//2**20, available_MiB=mem.free//2**20,
                disk_bytes=drive.total, free_bytes=drive.free, python=platform.python_version(),
                nvidia=read("nvidia-smi", "--query-gpu=name,driver_version,memory.total,memory.free,compute_cap",
                            "--format=csv"), blender=read(blender, "--version")[0],
                ffmpeg=read(BIN/"ffmpeg.exe", "-version")[0], ffprobe=read(BIN/"ffprobe.exe", "-version")[0])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--blender", type=Path, default=DEFAULT)
    parser.add_argument("--bench", action="store_true", help="12 rendus neutres en cache")
    args = parser.parse_args()
    CACHE.mkdir(exist_ok=True)
    data = inventory(args.blender)
    print(json.dumps(data, ensure_ascii=False, indent=2), flush=True)
    folder = CACHE / "bench"
    folder.mkdir(exist_ok=True)
    if args.bench:
        if not data['blender'].startswith('Blender 5.3.1'):
            raise SystemExit("Vérifiez la version de Blender avant de comparer.")
        env = dict(os.environ, OPTIX_CACHE_PATH=str(folder))
        subprocess.run([args.blender, "-b", "--factory-startup", "--disable-autoexec",
                        "--python-exit-code", "1", "-P", ROOT/"14_TOOLS/bench_cycles.py"],
                       env=env, cwd=folder, check=True)
        data["test"] = [json.loads((folder/(s+'.json')).read_text(encoding="utf-8"))
                        for s in ("CPU","CUDA","OPTIX")]
    dest = CACHE / ("station_" + datetime.datetime.now().strftime("%Y%m%d_%H%M%S_%f") + ".json")
    dest.write_text(json.dumps(data, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    print(dest.relative_to(ROOT))
    if any(str(x).find("Indisponible ") >= 0 for x in data.values()):
        sys.exit("Dépendance manquante. Voir le relevé.")


if __name__ == "__main__":
    main()
