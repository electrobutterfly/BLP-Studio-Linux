"""Hidden-window smoke test of desktop construction and native hooks."""
import tkinter as tk
import viewer

# Patch whichever Tk class run_gui actually instantiates (TkDnD on Linux).
base = tk.Tk
try:
    from tkinterdnd2 import TkinterDnD
    base = TkinterDnD.Tk
except ImportError:
    pass
original = base.__init__
def hidden(self, *args, **kwargs):
    original(self, *args, **kwargs)
    self.withdraw()
def smoke(self):
    self.update()
    assert hasattr(self, 'application_icon')
    assert hasattr(self, '_drop_handler')
    self.destroy()
base.__init__ = hidden
base.mainloop = smoke
viewer.run_gui()
print('PASS desktop construction, app icon, native file-drop hook and teardown')
