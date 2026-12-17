"""Run from anywhere with python3 optimize.py. Keep next to index.html."""
from pathlib import Path
from PIL import Image, features
import re, json, hashlib, html, io, os
root=Path(__file__).resolve().parent
os.chdir(root)
page=Path('index.html')
source=page.read_text(encoding='utf8')
pattern=r'<!-- previews:start -->.*?<!-- previews:end -->'
if not re.search(pattern,source,re.S): raise SystemExit('请先复制优化版 index.html')
if not features.check('webp'): raise SystemExit('请更新 Pillow 以支持 WebP')
out=Path('previews')
out.mkdir(exist_ok=True)
images={}
total=large=small=0
for path in sorted(Path('assets').glob('*/PNGS/*')):
    if path.suffix.lower() not in ('.png','.jpg','.jpeg') or not path.is_file() or path.name.startswith('.'): continue
    raw=path.stat().st_size
    with Image.open(path) as im:
        if getattr(im,'is_animated',False):continue
        w,h=im.size
        rgb=im.convert('RGBA' if 'A' in im.getbands() or 'transparency' in im.info else 'RGB')
        def encode(image,lossless):
            buf=io.BytesIO()
            image.save(buf,'WEBP',lossless=lossless,quality=90,method=5,icc_profile=im.info.get('icc_profile',''))
            return buf.getvalue()
        def save(data):
            dest=out/(hashlib.sha256(data).hexdigest()[:24]+'.webp')
            if not dest.exists():dest.write_bytes(data)
            return dest.as_posix()
        original=path.as_posix()
        big=original
        size=raw
        if path.suffix.lower()=='.png' and w<=16383 and h<=16383:
            data=encode(rgb,True)
            if len(data)<raw:
                big=save(data)
                size=len(data)
        mobile=big
        msize=size
        if w>960:
            data=encode(rgb.resize((960,max(1,round(h*960/w))),Image.Resampling.LANCZOS),False)
            if len(data)<size:
                mobile=save(data)
                msize=len(data)
        images[original]=[big,mobile,w,h]
        print(f'{original}   原图 {raw/1024:.0f} KB   电脑 {size/1024:.0f} KB   手机 {msize/1024:.0f} KB')
        total+=raw;large+=size;small+=msize
if not images:raise SystemExit('未找到 assets/项目名/PNGS/ 中的图片，请检查目录。')
txt=Path('projects.txt').read_text(encoding='utf-8-sig')
first=re.search(r'(?m)^\s*\[([a-z0-9-]+)\]\s*$',txt)
block=re.split(r'(?m)^\s*\[',txt[first.end():])[0] if first else ''
hint=''
if first and re.search(r'(?m)^\s*页数\s*[=：:]\s*[1-9]',block):
    fmt=re.search(r'(?m)^\s*格式\s*[=：:]\s*\.?([a-zA-Z]+)',block)
    key='assets/'+first[1]+'/PNGS/1.'+(fmt[1] if fmt else 'png')
    if key in images:
        big,mobile,_,_=images[key]
        for src,media in [(mobile,'(max-width: 600px)'),(big,'not all and (max-width: 600px)')]:
            hint+=f'<link rel="preload" as="image" fetchpriority="high" href="{html.escape(src)}" media="{media}">\n'
data=json.dumps(images,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
part='<!-- previews:start -->\n'+hint+'<script>const previews='+data+';</script>\n<!-- previews:end -->'
updated=re.sub(pattern,lambda _:part,source,count=1,flags=re.S)
temp=Path('index.html.tmp')
temp.write_text(updated,encoding='utf8')
temp.replace(page)
print(f'共 {len(images)} 张。全部浏览时预计电脑减少 {1-large/total:.1%}，手机减少 {1-small/total:.1%}。原图保持不变。')
