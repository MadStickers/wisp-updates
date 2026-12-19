"""Restore the approved APK from the unsigned CI artifact and package its matching source."""
import hashlib, json, zipfile, zlib
from pathlib import Path
from wisp_delta import apply

def sha(data):
    return hashlib.sha256(data).hexdigest()

prefix = 'WispVPN_Preview_2.3.11-wisp.8'
signed = apply(Path('Wisp-Preview-unsigned.apk').read_bytes(), Path('release/apk.wdelta').read_bytes())
if sha(signed) != '52c34a704f680e528de108383c92fb191132672f1863b8463c371cd6f9b086fa':
    raise ValueError('Unexpected APK')
Path(prefix + '_arm64-v8a.apk').write_bytes(signed)

layout = json.loads(zlib.decompress(Path('release/layout.json.z').read_bytes()))
for f in Path('release/docs').iterdir():
    (Path('WispVPN') / f.name).write_bytes(f.read_bytes())
tree = hashlib.sha256()
dest = Path(prefix + '_source.zip')
with zipfile.ZipFile(dest,'w') as archive:
    for name, modified, attrs in layout:
        path = Path(name)
        if path.parts[0] != 'WispVPN' or '..' in path.parts or path.is_symlink():
            raise ValueError(name)
        raw = path.read_bytes()
        tree.update(name.encode()+b'\0'+hashlib.sha256(raw).digest())
        info = zipfile.ZipInfo(name,tuple(modified))
        info.external_attr = attrs
        archive.writestr(info,raw,compress_type=zipfile.ZIP_DEFLATED,compresslevel=7)
if tree.hexdigest() != 'e5419ea4b997aba36d88428187bcc256917b3492a287eaa96756edcfb2860df7':
    raise ValueError('Contents differ from approved source archive')
with zipfile.ZipFile(dest) as z:
    if z.testzip() or len(z.namelist()) != 1048:
        raise ValueError('Unexpected source package')
print('Verified',len(layout),'source files. Archive SHA-256',sha(dest.read_bytes()))
