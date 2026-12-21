# 打卡異常檢核｜線上版 使用說明書

> 版本：#122｜2026/12/21（返回鈕一律可用、手機底部分頁列修正；#121 起網頁視覺風格依北部營業處 SKILL 第 8 節，版號改純數字序號）
> 這份文件是「打卡異常檢核」線上版**唯一的作業依據（SSOT）**。流程有改，只改這份；手動更新、Claude 排程更新都照這份做。

---

## 一、這是什麼

- 把業務王的 **工作規劃、打卡異常、客戶資料** 三份本月資料，做成大家用網址就能看的「打卡異常檢核」網頁。
- 判定規則和「督導管理系統儀表板」的異常打卡檢核一致，畫面與匯出功能都和本機版「打卡異常檢核工具 V117」相同。
- 線上版**只能看、篩選、匯出**，不能匯入新資料。更新資料要照第四節操作。

## 二、網址、密碼與檔案

| 項目 | 內容 |
|---|---|
| 網頁版 | https://yiamanda94.github.io/abnormal-data/ （手機打開會自動切成手機版） |
| 手機版 | https://yiamanda94.github.io/abnormal-data/m.html |
| GitHub repo | yiamanda94/abnormal-data（公開） |
| 密碼 | **TTL**（大小寫都可以）。可勾選「在這台裝置記住密碼」；右上角 🔐 登出可清除 |

repo 裡的檔案：

| 檔案 | 用途 | 什麼時候換 |
|---|---|---|
| `index.html` | 網頁版（電腦版） | 改版時 |
| `m.html` | 手機版（預設開手機畫面） | 改版時 |
| `data.json` | 加密後的資料 | **每次更新資料時只換這個檔** |
| `README.md` | 本說明書 | 流程有改時 |
| `產生程式/make_mobile.py` | 由 `index.html` 自動產生 `m.html` 與本機版兩檔（不要手改產出檔） | 改版時執行 |
| `tools/` | 排程產生 `data.json` 用（pack.js、enc.py） | 很少改 |

> ⚠️ repo 是公開的。`data.json` 用密碼加密過，直接打開只會看到亂碼。但密碼只有 3 個字母，只能擋住一般人誤看，擋不住有心人去猜，所以請不要放比現在更敏感的資料。

## 三、資料來源（業務王 ttl.unidyna.com，一律下載「本月 1 日～月底」）

| # | 資料 | 下載方式 | 備註 |
|---|---|---|---|
| ① | 工作規劃（工作管理匯出） | 本機工具上傳區 ①「工作規劃」連結 → 按「本月」→ ⬇️ 下載 | 連結內已帶好需要的欄位（含打卡時間、工作完成日期、衛星訊號異常、工作ID）；檔名：工作管理.xlsx（同名時瀏覽器可能直接覆蓋或加 (1)(2)） |
| ② | 打卡異常（北部，dept_id=1） | 開下面這個網址 → 按頁面右上的「匯出」按鈕（檔名：打卡異常YYYYMMDDhhmmss.xlsx） | 網址的日期要改成當月 |
| ③ | 客戶資料（客戶管理匯出） | 本機工具上傳區 ③「客戶資料」連結 → 預設勾選 7 類通路（不含室內外點）→ ⬇️ 下載 | 用來補「人員 → 營業所/課」對照與通路別（檔名：客戶資料YYYYMMDDhhmmss.xlsx） |

② 打卡異常的網址（例：2026 年 12 月）：

```
https://ttl.unidyna.com/ubmsys_checkin_error/lists?ch_id=&ch_store_id=&store_area_id=&filter=2&task_chk_type=&dept_id=1&group_id=&user_id=&user_area_id=&date_daterange=2026-12-01+%7E+2026-12-31&str_km=&end_km=
```

換月份時只改 `date_daterange=YYYY-MM-01+%7E+YYYY-MM-月底`（`%7E` 就是「~」）。

- 三份檔案都存在電腦的 **下載（Downloads）** 資料夾。
- 業務王要先登入。登入只能由本人操作，Claude 不代填帳號密碼。

## 四、更新資料的步驟（約 5 分鐘）

1. **下載三份資料**：照第三節下載，確認都是本月區間。
2. **在本機版工具裡匯入**：用電腦打開最新的本機版 `YYYYMMDD_打卡異常檢核工具_序號.html`（例 `20261218_打卡異常檢核工具_121.html`）（直接雙擊），把三份檔一起拖進上傳區。檔案放錯格會依表頭自動歸位。
3. **檢查**（Top 5，只看這幾項）：
   - 上傳區下方顯示的工作規劃區間＝本月 1 日～今天
   - 「打卡異常 採用 N／M 筆」中的 N 不是 0
   - 沒有出現「沒有重疊」或「只涵蓋部分日期」的黃色提醒
   - 人員彙總有資料，營業所不全都是「其他」（全是「其他」代表 ③ 客戶資料沒放）
   - 數字和上次相比沒有異常的暴增或暴減
4. **產生資料檔**：按工具列「輸出」群組的 **🌐 產生 GitHub 資料檔**，會下載一個加密好的 `data.json`。
5. **上傳到 GitHub**：到 https://github.com/yiamanda94/abnormal-data → **Add file → Upload files** → 拖入 `data.json` → **Commit changes**。這會直接取代舊檔。
6. **確認網站**：等 1～2 分鐘，打開網頁版，確認右上角或上傳區顯示的「資料更新」時間是剛剛那一次。已經開著網頁的人，最慢 5 分鐘內會自動換上新資料，畫面下方會跳「已自動更新」。

**完成定義（DoD）**：網站顯示的「資料更新」時間＝這次產生的時間，而且第 3 步的 5 項檢查都通過。少了任何一項，都不算完成。

## 五、給 Claude 排程的執行規則

- 排程名稱：「每天 9:00／16:00 更新打卡異常追蹤」，每天兩次（實際啟動時間會比整點提早十幾分鐘，避開整點擁塞）。
- 排程的**唯一依據就是本說明書**（repo 裡的 README.md）。流程有改，只改這份；排程每次都會重新讀取。
- 完整的執行步驟寫在文末的「附錄：排程自動更新步驟」。

1. 瀏覽器一律用 **易方馨這台電腦（laptop-mti7vcrd，Windows 使用者 yiama）的內建瀏覽器**，不改用其他電腦或雲端瀏覽器。
2. 業務王或 GitHub 如果停在登入頁，就停下來通知本人登入，不代填帳號密碼。
3. 只取**這次執行開始後**才下載進「下載」資料夾的檔案，不拿舊檔充數。
4. `data.json` 一律用 `tools/pack.js`＋`tools/enc.py` 產生（gzip＋AES-GCM，密碼 TTL），和工具內「🌐 產生 GitHub 資料檔」是同一種格式。不可以上傳未加密的資料。
5. 只換 `data.json`；`index.html`、`m.html` 只有改版時才換。
6. 做完要回報：資料區間、工作規劃筆數、打卡異常筆數（採用／總筆數）、客戶資料筆數、樣態合計（排除前）、網站上看到的「資料更新」時間。
7. 任何一步失敗，都要公開回報是哪一步、什麼原因（推播＋訊息），不要用舊資料硬補，也不要上傳。

## 六、改版（換 index.html／m.html）

- **`index.html` 是唯一來源**；其他三個檔一律用 `python3 產生程式/make_mobile.py --local <輸出資料夾>` 產生，只差三個開關：

| 檔案 | `SITE_MODE` | `DEF_VIEW` | 用途 |
|---|---|---|---|
| `YYYYMMDD_打卡異常檢核工具_序號.html` | false | auto | 本機版，可匯入、可產生 data.json |
| `YYYYMMDD_打卡異常檢核工具_手機版_序號.html` | false | m | 本機手機版 |
| `index.html` | true | auto | 線上網頁版 |
| `m.html` | true | m | 線上手機版 |

- 判定規則以「督導管理系統儀表板」為準：要改規則，先改儀表板，再改本工具。
- 版號＝一路遞增的純數字序號（#121 → #122，不用小數點）。每次改版一起改：`<title>`、畫面黃膠囊 `#ver`、標題列產出時間 `#hmeta`、`const VER`、檔頭版本紀錄，並更新本說明書最上方的版本與第八節。線上檔名 `index.html`、`m.html`、`data.json` 固定不變。
- 畫面風格以北部營業處 SKILL 第 8 節為準（主色藍 #0058a3、強調黃 #ffdb00、膠囊按鈕、灰底圓角卡片、白底兩列標題＋「← 返回」與麵包屑、手機版底部分頁列）。

## 七、常見問題

| 狀況 | 原因／處理 |
|---|---|
| 打開網頁一直顯示「資料載入中」 | `data.json` 不存在或上傳失敗，重新做第四節第 5 步 |
| 密碼對了卻進不去 | `data.json` 不是用工具按鈕產生的，重新產生後再上傳 |
| 定位偏移、臨時點異地離站都是 0 | ② 打卡異常沒放，或日期區間不對。這不代表沒有異常 |
| 營業所/課 全部顯示「其他」 | ③ 客戶資料沒放 |
| 手機版和電腦版數字不一樣 | 手機版開啟時門檻一律先設 0（全部顯示），電腦版用標準門檻；在手機版總覽的「⚙️ 門檻設定」可改門檻 |
| 手機版怎麼回上一頁 | 按標題下方的「← 返回」，或手機本身的返回鍵 |
| 手機打開是電腦版 | 按標題列黃色「📱 手機版」切換（手機版按「💻 電腦版」切回），這台裝置會記住選擇 |
| 截圖、Excel、PDF 匯出 | 需要連網載入 cdnjs 元件；公司網路擋住時，這些功能會失效 |

## 八、版本紀錄

| 版本 | 日期 | 內容 |
|---|---|---|
| #122 | 2026/12/21 | 「← 返回」一律為藍底白字膠囊且可用：有上一層回上一層、其他分頁回人員彙總、最上層回入口頁（portal）；手機版最上方無上一層時顯示「← 返回入口」；手機底部分頁列改 6 格平均撐滿、圓點改圖示＋文字。判定、門檻、匯出內容不變 |
| #121 | 2026/12/18 | 網頁視覺風格改北部營業處 SKILL：藍黃配色、膠囊按鈕、灰底圓角卡片、白底兩列標題（版本黃膠囊＋資料截至／產出時間＋分頁膠囊；第二列「← 返回」＋麵包屑）、表頭白底黑粗底線；手機版預設淺色、返回鈕移到最上方、分頁改固定底部；版號改純數字；新增 產生程式/make_mobile.py。判定、門檻、匯出內容不變 |
| V120 | 2026/12/21 | 附錄 B-1 補「第一次匯出沒產生檔案就再點一次」（12/21 連續兩次發生） |
| V120 | 2026/12/17 | 附錄 B 改為「頁面上點連結」下載（fetch＋blob 與 navigate 實測失敗）；工作規劃檔名改用伺服器的 工作管理.xlsx；D-2 不代填網站密碼，樣態合計請本人確認 |
| V120 | 2026/12/17 | 新增排程「每天 9:00／16:00 更新打卡異常追蹤」與附錄；repo 新增 tools/（pack.js、enc.py） |
| V120 | 2026/12/16 | 手機版加「← 返回」：分頁列最左顯示「← 返回○○」，回到上一個畫面（分頁、篩選、捲動位置都還原）；手機的返回鍵也可以用，最多記 30 層 |
| V119 | 2026/12/16 | 手機版排版優化：門檻收進「⚙️ 門檻設定」底部抽屜、KPI 改 2×2、樣態卡片 2 欄精簡、標題單行、篩選預設收合（已選條件顯示標籤）、分頁吸頂且選中為實心色、0 項卡片變淡並可隱藏、營業所排行改列表＋比例條 |
| V118 | 2026/12/16 | 手機版每張樣態卡片內加門檻輸入，手機版門檻預設 0，卡片下方備註電腦版標準門檻；備查分頁加四小時備查門檻 |
| V117 | 2026/12/14 | 建立線上版（網頁版＋手機版）與本說明書；新增「🌐 產生 GitHub 資料檔」；版面改藍白（比照訪頻追蹤），新增手機版畫面 |

---

## 附錄：排程自動更新步驟（每次執行照做）

**A. 前置檢查**
1. `get_device_info`：deviceName 必須是 `laptop-mti7vcrd`，`C:\Users\yiama\Downloads` 要在 connectedFolders；缺的話用 `device_request_folder_access` 請求一次。失敗就停止並通知。
2. 記下開始時間 T0（台北時間）。本月區間：`YYYY-MM-01` ～ 當月最後一天。

**B. 在內建瀏覽器下載三份資料**（`mcp__remote-devices__Claude_Browser__*`）

1. **打卡異常**：用 `preview_start` 開下面的網址（日期換成本月）。如果被導到 `/ubmsys/login`，就停止並通知本人登入。
   `https://ttl.unidyna.com/ubmsys_checkin_error/lists?ch_id=&ch_store_id=&store_area_id=&filter=2&task_chk_type=&dept_id=1&group_id=&user_id=&user_area_id=&date_daterange=YYYY-MM-01+%7E+YYYY-MM-DD&str_km=&end_km=`
   頁面載入後（先等約 3 秒），用 `javascript_tool` 執行 `document.querySelector('a.btn-contrast[href*="lists/1"]').click()`（就是頁面上的「匯出」按鈕）。檔名是 `打卡異常YYYYMMDDhhmmss.xlsx`。
   > ⚠️ 下載一律用「在頁面上建立一般連結再點它」。不可以用 fetch＋blob（會跳出另存新檔視窗，檔案存不進「下載」），也不可以用 `navigate` 直接開匯出網址（會回 denied or failed）。2026/12/17 實測：只有點連結的方式成功。
   > 每次 `javascript_tool` 只做一件事，不要在裡面等太久（超過 45 秒會逾時）。
   > 已知狀況（2026/12/21 連續兩次）：第一次點「匯出」常常沒有產生檔案。第 4 步若只缺打卡異常檔，就再點一次「匯出」，等約 40 秒後重查；還是缺才停止回報。
2. **工作規劃**：在同一個業務王分頁，用 `javascript_tool` 建立連結並點擊：
   ```js
   const r=encodeURIComponent('YYYY-MM-01 ~ YYYY-MM-DD');
   const u='/ubmsys_task/lists?taskExport=1&task_is_review=&dept_id=&user_id=&task_tag_id=&project_id=&mission_id=&task_is_success=&ch_id=&ch_store_id=&cust_id=&period=0&interval_type=1&task_title=&task_matter_id=&ch_store_area=&area_id=&task_daterange='+r+'&title=batch_delete,period_work_date,department,salesman,accompany_supervisor,read_status,executive_task,task_proccess,channel,channel_store_code,channel_store,customer_name,channel_store_address,customer_lvl,created_date,status,create_user,checkin_time,mobile_fake_gps,mobile_root,task_finish_date,task_note,task_id,management,';
   const a=document.createElement('a');a.href=u;a.textContent='x';document.body.appendChild(a);a.click();a.remove();'clicked'
   ```
   檔名是伺服器給的 `工作管理.xlsx`，會**直接蓋掉**「下載」裡同名的舊檔。這是已知取捨，靠下面第 4 步的「修改時間 ≥ T0」確保拿到的是這次的檔。
3. **客戶資料**：約 10 秒後，用 `javascript_tool` 以同樣方式點連結（預設 7 類通路，不含室內外點）。檔名是 `客戶資料YYYYMMDDhhmmss.xlsx`。
   ```js
   const u='/ubmsys_customer/export/?ch_id=&ch_store_id=&store_area_id=&dept_id=&group_id=&user_id=&user_area_id=&filter=2&channel_store_category_ids%5B%5D=2&channel_store_category_ids%5B%5D=3&channel_store_category_ids%5B%5D=6&channel_store_category_ids%5B%5D=7&channel_store_category_ids%5B%5D=8&channel_store_category_ids%5B%5D=9&channel_store_category_ids%5B%5D=10&create_daterange=&edit_daterange=&keyword=';
   const a=document.createElement('a');a.href=u;a.textContent='x';document.body.appendChild(a);a.click();a.remove();'clicked'
   ```
4. 等 30～90 秒，用 `device_list_dir` 看「下載」資料夾，三類檔各取**修改時間 ≥ T0 的最新一份**：`打卡異常*.xlsx`、`工作管理*.xlsx`、`客戶資料*.xlsx`。缺檔就再等 60 秒重查一次；還是缺就停止並回報，不要用舊檔。

**C. 產生 data.json 並上傳**
1. 用 `device_stage_files` 把三個檔傳到工作區。
2. 用 `add_repo`（yiamanda94/abnormal-data，push）把 repo clone 下來，到 `tools/` 執行 `npm i`，並確認 `python3 -c "import cryptography"` 可用（不行就 `pip install cryptography --break-system-packages`）。
3. 執行 `node tools/pack.js <工作規劃檔> <打卡異常檔> <客戶資料檔> /tmp/p.json`，最後一行是摘要 JSON；再執行 `python3 tools/enc.py /tmp/p.json data.json`。
4. **檢查**（全部通過才上傳）：
   - plan ＞ 0、f3 ＞ 0
   - planFrom 是本月 1 日
   - planTo 是今天或昨天（每月 1 日早上那一次，planTo 等於當天即可）
   - anom ≥ 0：當月初還沒有打卡異常是正常的，回報時註明即可
5. `git commit -m "資料更新 YYYY-MM-DD HH:MM"`，然後 push 到 main。只提交 data.json。

**D. 確認網站並回報**
1. 等 60～120 秒後，用內建瀏覽器打開 `https://yiamanda94.github.io/abnormal-data/`，用 `javascript_tool` 執行 `(await (await fetch('data.json?t='+Date.now())).json()).createdAt`，結果必須等於這次的 createdAt。不相等就再等 60 秒重試一次。
2. 讀分析數字：Claude 不代填任何密碼欄位（包括網站密碼），所以不進入網頁。「樣態合計（排除前）、排除項數」在回報中註明「請本人進網站確認」。
3. 用 SendUserMessage 回報，必要時加 PushNotification，內容包括：
   - 資料區間
   - 工作規劃筆數
   - 打卡異常 採用／總筆數
   - 客戶資料筆數
   - 樣態合計（排除前）、排除項數：註明「請本人進網站確認」
   - 網站「資料更新」時間
4. 這次下載的檔案留在「下載」資料夾，不刪除。
