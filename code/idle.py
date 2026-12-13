import sys, os, ctypes
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try:
    ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x40)  # IDLE
except Exception:
    pass
