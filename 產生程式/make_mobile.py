"""以 index.html 為唯一來源，產生其他版本（不要手改產出檔）。
用法：
  python3 產生程式/make_mobile.py                 → 產生 m.html（線上手機版）
  python3 產生程式/make_mobile.py --local 輸出資料夾 → 另產生本機版兩檔：
      YYYYMMDD_打卡異常檢核工具_序號.html、YYYYMMDD_打卡異常檢核工具_手機版_序號.html
"""
import re, sys, datetime, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
src = (root / 'index.html').read_text(encoding='utf-8')
def sw(s, old, new):
    assert s.count(old) == 1, old
    return s.replace(old, new)
mob = lambda s: sw(s, "const DEF_VIEW='auto';", "const DEF_VIEW='m';")
(root / 'm.html').write_text(mob(src), encoding='utf-8')
print('m.html')
if '--local' in sys.argv:
    out = pathlib.Path(sys.argv[sys.argv.index('--local') + 1])
    ver = re.search(r"const VER='(\d+)';", src).group(1)
    day = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).strftime('%Y%m%d')
    loc = sw(src, 'const SITE_MODE=true,', 'const SITE_MODE=false,')
    loc = re.sub(r'<title>打卡異常檢核（線上版）', '<title>打卡異常檢核工具 ', loc, count=1)
    for name, s in ((f'{day}_打卡異常檢核工具_{ver}.html', loc), (f'{day}_打卡異常檢核工具_手機版_{ver}.html', mob(loc))):
        (out / name).write_text(s, encoding='utf-8'); print(out / name)
