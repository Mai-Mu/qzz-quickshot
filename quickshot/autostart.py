"""Register the current Quickshot launcher for the Windows user's next logon."""

import sys
from pathlib import Path


_RUN_KEY = r"Software\Microsoft\Windows\CurrentVersion\Run"
_RUN_ENTRY = "qzz-quickshot"
_MAX_COMMAND_LENGTH = 260


def _startup_command() -> str:
    executable = Path(sys.executable).absolute()
    if not executable.is_file():
        raise OSError("找不到瞬截的启动程序。")
    if getattr(sys, "frozen", False):
        command = f'"{executable}"'
    else:
        script = Path(__file__).resolve().parent.parent / "run_quickshot.py"
        if not script.is_file():
            raise OSError("找不到瞬截的源码启动脚本。")
        pythonw = executable.with_name("pythonw.exe")
        if pythonw.is_file():
            executable = pythonw
        command = f'"{executable}" "{script}"'
    if len(command.encode("utf-16-le")) // 2 > _MAX_COMMAND_LENGTH:
        raise OSError("开机自启路径过长，请把瞬截移到路径较短的目录后重试。")
    return command


def _registered_command() -> str | None:
    import winreg

    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, _RUN_KEY, access=winreg.KEY_QUERY_VALUE) as key:
            command, kind = winreg.QueryValueEx(key, _RUN_ENTRY)
    except FileNotFoundError:
        return None
    return command if kind in (winreg.REG_SZ, winreg.REG_EXPAND_SZ) and command.strip() else None


def is_enabled() -> bool:
    """Return whether Quickshot has a startup registration for this user."""
    return _registered_command() is not None


def set_enabled(enabled: bool) -> None:
    """Set or remove only Quickshot's per-user startup entry."""
    import winreg

    if enabled:
        command = _startup_command()
        if command == _registered_command():
            return
        with winreg.CreateKeyEx(winreg.HKEY_CURRENT_USER, _RUN_KEY, access=winreg.KEY_SET_VALUE) as key:
            winreg.SetValueEx(key, _RUN_ENTRY, 0, winreg.REG_SZ, command)
    else:
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, _RUN_KEY, access=winreg.KEY_SET_VALUE) as key:
                winreg.DeleteValue(key, _RUN_ENTRY)
        except FileNotFoundError:
            pass
