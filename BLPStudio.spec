# Portable one-file build recipe. No machine-specific paths.
# Output executable: build/BLP-Studio-Linux
import sys
a = Analysis(['blp_studio.py'], pathex=[], binaries=[], datas=[('Application.png','.'),('VERSION','.'),('LICENSE','.'),('ASSETS.md','.'),('THIRD_PARTY_NOTICES.md','.'),('licenses','licenses')],
             hiddenimports=['viewer','PIL._tkinter_finder'], hookspath=[], hooksconfig={},
             runtime_hooks=[], excludes=['numpy'], noarchive=False, optimize=0)
# Build with: python -m PyInstaller --noconfirm --distpath build --workpath build/work BLPStudio.spec
pyz = PYZ(a.pure)
exe = EXE(pyz, a.scripts, a.binaries, a.datas, [], name='BLP-Studio-Linux',
          debug=False, bootloader_ignore_signals=False, strip=False, upx=True,
          upx_exclude=[], runtime_tmpdir=None, console=True,
          disable_windowed_traceback=False, argv_emulation=False,
          target_arch=None, codesign_identity=None, entitlements_file=None,
          icon='Application.ico' if sys.platform == 'win32' else None)
