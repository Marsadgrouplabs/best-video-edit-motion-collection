"""Windows only: get FriBiDi so Pillow can join Arabic letters (raqm).

Usage: python setup_windows.py
Downloads the official MSYS2 package mingw-w64-ucrt-x86_64-fribidi 1.0.18 (about 70 KB), checks its SHA-256,
takes libfribidi-0.dll out of it, checks that too, and puts it in ../bin. Nothing is installed in Windows itself.
English captions do not need this. Ask the user before running it.
"""
import os, sys, hashlib, subprocess, tempfile, urllib.request, shutil

URL = 'https://repo.msys2.org/mingw/ucrt64/mingw-w64-ucrt-x86_64-fribidi-1.0.18-1-any.pkg.tar.zst'
PKG_SHA256 = '4837d3626349c617aaa2db3d116f9b7ea208b11644f507a6a83eab36bb3ac920'
DLL_SHA256 = '4c775e98b38991c93affaf71f088306b37fd2c0d94ff8a90c4906db4669746c9'
BIN = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'bin'))
DLL = os.path.join(BIN, 'libfribidi-0.dll')


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def main():
    if sys.platform != 'win32':
        raise SystemExit('Not Windows: use brew install fribidi (Mac) or apt-get install -y libraqm0 libfribidi0 (Linux).')
    if os.path.exists(DLL) and sha256(DLL) == DLL_SHA256:
        print('FriBiDi already in place:', DLL)
        return
    tmp = tempfile.mkdtemp()
    pkg = os.path.join(tmp, 'fribidi.pkg.tar.zst')
    print('downloading FriBiDi from the official MSYS2 repository ...', flush=True)
    urllib.request.urlretrieve(URL, pkg)
    if sha256(pkg) != PKG_SHA256:
        raise SystemExit('FriBiDi package checksum does not match: not used.')
    tar = os.path.join(os.environ.get('SystemRoot', r'C:\Windows'), 'System32', 'tar.exe')
    subprocess.run([tar, '-xf', pkg, '-C', tmp], check=True)
    src = os.path.join(tmp, 'ucrt64', 'bin', 'libfribidi-0.dll')
    if sha256(src) != DLL_SHA256:
        raise SystemExit('FriBiDi DLL checksum does not match: not used.')
    os.makedirs(BIN, exist_ok=True)
    shutil.copy2(src, DLL)
    lic = os.path.join(tmp, 'ucrt64', 'share', 'licenses', 'fribidi', 'COPYING')
    if os.path.exists(lic):
        shutil.copy2(lic, os.path.join(BIN, 'FRIBIDI-LICENSE.txt'))
    shutil.rmtree(tmp, ignore_errors=True)
    print('FriBiDi ready:', DLL)


if __name__ == '__main__':
    main()
