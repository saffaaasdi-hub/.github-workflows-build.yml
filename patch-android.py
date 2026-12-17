import re, shutil, pathlib
root = pathlib.Path('android/app/src/main')
m = root / 'AndroidManifest.xml'
x = m.read_text(encoding='utf-8')
if 'usesCleartextTraffic' not in x:
    x = x.replace('<application', '<application android:usesCleartextTraffic="true"', 1)
if 'android.software.leanback' not in x:
    x = x.replace('<application',
        '<uses-feature android:name="android.software.leanback" android:required="false" />\n'
        '    <uses-feature android:name="android.hardware.touchscreen" android:required="false" />\n'
        '    <application', 1)
if 'LEANBACK_LAUNCHER' not in x:
    x = re.sub(r'(<category android:name="android.intent.category.LAUNCHER"\s*/>)',
               r'\1\n                <category android:name="android.intent.category.LEANBACK_LAUNCHER" />', x, 1)
m.write_text(x, encoding='utf-8')
dst = root / 'java/com/safa/iptv/MainActivity.java'
dst.parent.mkdir(parents=True, exist_ok=True)
shutil.copy('native/MainActivity.java', dst)
print('patched OK')
