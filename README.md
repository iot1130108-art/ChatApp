# Simple Full Stack Render Demo

這是一個簡單的全端聊天範例：瀏覽器中的前端頁面會把使用者輸入的訊息送到 FastAPI 後端，再將後端回覆顯示在畫面上。

## 專案結構

```text
simple-fullstack-render-demo/
├── .venv/                 # 專案專用 Python 虛擬環境
├── backend/
│   ├── main.py             # FastAPI API
│   └── requirements.txt    # Python 套件清單
└── frontend/
    ├── index.html          # 聊天頁面
    ├── script.js           # 呼叫 API 的前端邏輯
    └── style.css            # 頁面樣式
```

## 現在正在做什麼？

1. 前端網頁提供訊息輸入框與聊天紀錄。
2. 使用者送出訊息後，`frontend/script.js` 會向後端發送 `POST /api/message` 請求。
3. `backend/main.py` 的 FastAPI API 依照訊息內容產生回覆，並回傳 JSON。
4. 前端接到回覆後，將它顯示在聊天紀錄中。

前端預設會呼叫這個本機 API：

```javascript
const API_URL = "http://127.0.0.1:8000";
```

## 目前本機服務

| 服務 | 網址 | 用途 |
| --- | --- | --- |
| Frontend | http://127.0.0.1:5500 | 開啟聊天網頁 |
| Backend API | http://127.0.0.1:8000 | 處理前端訊息 |
| FastAPI 文件 | http://127.0.0.1:8000/docs | 測試與查看 API |

## 手動啟動

在專案根目錄啟用虛擬環境：

```powershell
.\.venv\Scripts\Activate.ps1
```

啟動後端：

```powershell
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

後端成功時會顯示：

```text
Uvicorn running on http://127.0.0.1:8000
```

啟動前端可使用 VS Code 的 Live Server：右鍵點選 `frontend/index.html`，選擇 **Open with Live Server**。也可以在 `frontend` 目錄執行：

```powershell
..\.venv\Scripts\python.exe -m http.server 5500 --bind 127.0.0.1
```

然後開啟 http://127.0.0.1:5500。

## 推送到 GitHub

本專案目前不部署到 Render。GitHub 可用來保存與分享完整專案；GitHub Pages 則只能發布 `frontend/` 的靜態網頁，不能執行 FastAPI 後端。

詳細推送與 GitHub Pages 設定請見 [前後端部署.md](前後端部署.md)。
