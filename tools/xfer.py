#!/usr/bin/env python3
"""排程用：把內建瀏覽器傳回的 base64 分段組回 xlsx（不經瀏覽器下載，不跳存檔視窗）。

用法：
  python3 tools/xfer.py extract <分段目錄> <工具結果檔...>
      從 browser_batch 的結果檔抓出 "f1|位移|base64" 字串（可用 @@ 串接多段），存成 <分段目錄>/f1_00000000.txt …
      被截斷的段會印 incomplete，需重抓那一段。
  python3 tools/xfer.py build <分段目錄> <輸出目錄> '<B-2 回傳的 JSON>'
      依 B-2 的長度與 SHA-256 檢查每個檔，全部吻合才寫出 xlsx（檔名用伺服器給的檔名）。
      任一檔不吻合就結束碼 1，不寫任何檔。
"""
import base64, glob, hashlib, json, os, re, sys


def extract(chunk_dir, files):
    os.makedirs(chunk_dir, exist_ok=True)
    dec = json.JSONDecoder()
    for f in files:
        raw = open(f, encoding='utf-8').read()
        try:
            items = json.loads(raw)
            texts = [x.get('text', '') for x in items] if isinstance(items, list) else [raw]
        except Exception:
            texts = [raw]
        for t in texts:
            for m in re.finditer(r'"(f\d)\|(\d+)\|', t):
                try:
                    s, _ = dec.raw_decode(t, m.start())
                except Exception:
                    print('incomplete', m.group(1), m.group(2))
                    continue
                for part in s.split('@@'):
                    k, off, b = part.split('|', 2)
                    open(os.path.join(chunk_dir, f'{k}_{int(off):08d}.txt'), 'w').write(b)
                    print('ok', k, off, len(b))


def build(chunk_dir, out_dir, manifest):
    man = json.loads(manifest)
    os.makedirs(out_dir, exist_ok=True)
    data, bad = {}, []
    for k, v in man.items():
        s = ''.join(open(p).read() for p in sorted(glob.glob(os.path.join(chunk_dir, f'{k}_*.txt'))))
        ok = len(s) == v['b64'] and hashlib.sha256(s.encode()).hexdigest() == v['sha']
        print(k, v['name'], 'OK' if ok else f'不吻合（收到 {len(s)}／應為 {v["b64"]}）')
        if not ok:
            bad.append(k)
        data[k] = s
    if bad:
        sys.exit(1)
    for k, v in man.items():
        p = os.path.join(out_dir, v['name'])
        open(p, 'wb').write(base64.b64decode(data[k]))
        print('寫出', p)


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'extract':
        extract(sys.argv[2], sys.argv[3:])
    elif cmd == 'build':
        build(sys.argv[2], sys.argv[3], sys.argv[4])
    else:
        print(__doc__)
        sys.exit(2)
