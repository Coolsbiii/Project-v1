from __future__ import annotations

import ctypes
import sys
import uuid
from ctypes import wintypes
from pathlib import Path

IS_WINDOWS = sys.platform == "win32"

LOCAL_APPDATA_LOW = "{A520A1A4-1780-4FF6-BD18-167343C5AF16}"
DOWNLOADS = "{374DE290-123F-4565-9164-39C4925E467B}"
DESKTOP = "{B4BFCC3A-DB2C-424C-B029-7FE99A87C641}"
DOCUMENTS = "{FDD39AD0-238F-46AF-ADB4-6C85480369C7}"

_DRIVE_FIXED = 3
_TH32CS_SNAPPROCESS = 0x2
_INVALID_HANDLE = ctypes.c_void_p(-1).value


class _GUID(ctypes.Structure):
    _fields_ = [("Data1", wintypes.DWORD), ("Data2", wintypes.WORD),
                ("Data3", wintypes.WORD), ("Data4", ctypes.c_ubyte * 8)]


class _PROCESSENTRY32W(ctypes.Structure):
    _fields_ = [("dwSize", wintypes.DWORD), ("cntUsage", wintypes.DWORD),
                ("th32ProcessID", wintypes.DWORD), ("th32DefaultHeapID", ctypes.c_size_t),
                ("th32ModuleID", wintypes.DWORD), ("cntThreads", wintypes.DWORD),
                ("th32ParentProcessID", wintypes.DWORD), ("pcPriClassBase", ctypes.c_long),
                ("dwFlags", wintypes.DWORD), ("szExeFile", wintypes.WCHAR * 260)]


def known_folder(folder_id: str) -> Path | None:
    if not IS_WINDOWS:
        return None
    guid = _GUID.from_buffer_copy(uuid.UUID(folder_id).bytes_le)
    out = ctypes.c_wchar_p()
    shell32 = ctypes.windll.shell32
    shell32.SHGetKnownFolderPath.argtypes = [ctypes.POINTER(_GUID), wintypes.DWORD,
                                             wintypes.HANDLE, ctypes.POINTER(ctypes.c_wchar_p)]
    try:
        if shell32.SHGetKnownFolderPath(ctypes.byref(guid), 0, None, ctypes.byref(out)) != 0:
            return None
        return Path(out.value)
    finally:
        ctypes.windll.ole32.CoTaskMemFree(out)


def fixed_drives() -> list[Path]:
    if not IS_WINDOWS:
        return []
    kernel32 = ctypes.windll.kernel32
    mask = kernel32.GetLogicalDrives()
    roots = [f"{chr(65 + i)}:\\" for i in range(26) if mask & (1 << i)]
    return [Path(r) for r in roots if kernel32.GetDriveTypeW(ctypes.c_wchar_p(r)) == _DRIVE_FIXED]


def running_exe_names() -> set[str]:
    if not IS_WINDOWS:
        return set()
    kernel32 = ctypes.windll.kernel32
    kernel32.CreateToolhelp32Snapshot.restype = wintypes.HANDLE
    snapshot = kernel32.CreateToolhelp32Snapshot(_TH32CS_SNAPPROCESS, 0)
    if snapshot in (None, _INVALID_HANDLE):
        return set()
    names = set()
    entry = _PROCESSENTRY32W()
    entry.dwSize = ctypes.sizeof(entry)
    try:
        more = kernel32.Process32FirstW(snapshot, ctypes.byref(entry))
        while more:
            names.add(entry.szExeFile.lower())
            more = kernel32.Process32NextW(snapshot, ctypes.byref(entry))
    finally:
        kernel32.CloseHandle(snapshot)
    return names


def is_running(exe_name: str) -> bool:
    return exe_name.lower() in running_exe_names()
