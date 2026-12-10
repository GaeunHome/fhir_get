# 取得 FHIR 資料庫的值

[![Python](https://img.shields.io/badge/Python-3-3776AB)](https://www.python.org/)
[![FHIR](https://img.shields.io/badge/FHIR-R4-E44D26)](https://www.hl7.org/fhir/)
[![Docker](https://img.shields.io/badge/Docker-Compose-2496ED)](https://www.docker.com/)

112學年度第1學期「資訊管理專題」（MI652L）練習：以 Docker Compose 在本機架設 HAPI FHIR 伺服器，再用 Python 透過 FHIR REST API 讀取預約（Appointment）資料。

## 專案簡介

FHIR（Fast Healthcare Interoperability Resources）是 HL7 制定的醫療資料交換標準，每一種資料（病人、醫師、預約……）都是一個 Resource，透過 REST API 存取。本專案練習 FHIR 的「讀取」端：

- 不依賴公用測試伺服器，在本機用容器架一台 FHIR 伺服器當作資料庫。
- 以 HTTP GET 查詢 `Appointment` 資源，解析回傳的 Bundle，印出每筆預約的內容。

## 系統設計

```
docker compose up ──▶ HAPI FHIR 伺服器（localhost:8080/fhir）
                              ▲
                              │ GET /fhir/Appointment
                              │ 回傳 Bundle（JSON）
src/get_appointments.py ──────┘
        │
        └─▶ 逐筆讀取 entry[].resource，印出預約資訊
```

| 元件 | 說明 |
|------|------|
| `docker-compose.yml` | 使用官方映像檔 `hapiproject/hapi`，對外開放 `8080` port，資料存在 Docker volume `hapi-data`，容器重開資料仍會保留。 |
| `src/get_appointments.py` | 呼叫 `GET /fhir/Appointment`，從 Bundle 的 `entry` 取出每筆 Appointment 的 `description`、`start`、`end` 與第一位參與者的 `actor.reference`（例如 `Patient/1`）；搜尋結果有分頁時，依 Bundle `link` 中 `relation` 為 `next` 的網址讀完所有分頁。 |

### 讀取的欄位

| 欄位 | 意義 |
|------|------|
| `description` | 預約說明 |
| `start` / `end` | 預約開始與結束時間 |
| `participant[0].actor.reference` | 參與者的參照，例如 `Patient/1`、`Practitioner/2` |

## 使用說明

- 啟動後可在瀏覽器開啟 `http://localhost:8080/fhir`，以 HAPI FHIR 的網頁介面新增或查詢資料。
- Appointment 的 `participant` 若要參照 Patient 或 Practitioner，FHIR 資料庫中須先建立對應資料，否則伺服器會回應 400。
- FHIR 資料庫中每筆資料都有自己的 `id`，代表進入資料庫的順序。

## 專案結構

```
fhir_get/
├── src/
│   └── get_appointments.py  # 讀取 FHIR Appointment 資料主程式
├── docker-compose.yml       # FHIR 伺服器（HAPI FHIR）容器設定
├── requirements.txt
├── .gitignore
└── README.md
```

## 快速開始

```bash
# 安裝套件
pip install -r requirements.txt

# 啟動 FHIR 伺服器（第一次啟動需等待約 1 分鐘）
docker compose up -d

# 執行取值程式
python src/get_appointments.py
```
