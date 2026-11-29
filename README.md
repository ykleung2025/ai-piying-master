# AI 皮影戲大師｜第三階段

這是「AI 皮影戲大師」第三階段：動作評分挑戰。開啟鏡頭，跟著畫面示範做動作，頁面會為手臂、身軀和雙腿評分。

## 如何在本機開啟

鏡頭只可以在 `http://localhost` 或 HTTPS 下使用。請勿用 `file://` 直接開啟檔案，也不要使用 Google Drive 預覽，否則瀏覽器不會開放相機。

在儲存庫根目錄啟動一個簡單的靜態網頁伺服器：

```bash
python -m http.server 8000
```

然後用瀏覽器開啟 http://localhost:8000 ，再按「開始鏡頭」。

如果 `python` 不是 Python 3，請改用：

```bash
python3 -m http.server 8000
```
