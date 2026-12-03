# 取得 FHIR 資料庫的值

[![Python](https://img.shields.io/badge/Python-3-3776AB)](https://www.python.org/)
[![FHIR](https://img.shields.io/badge/FHIR-R4-E44D26)](https://www.hl7.org/fhir/)
[![Docker](https://img.shields.io/badge/Docker-Compose-2496ED)](https://www.docker.com/)

## 專案描述

透過 Python 從本地 FHIR 資料庫取得醫療資料，使用 Docker Compose 架設 FHIR 伺服器。

## 使用方式

### 不需使用公用伺服器

1. 使用根目錄的 `docker-compose.yml` 啟動 HAPI FHIR 伺服器，以 `8080` 此 port 當作 FHIR 資料庫。
2. 輸入 `http://localhost:8080/fhir`。

### 使用 Appointment 資料表

1. Appointment 的 participant，若是需要 Patient 或是 Practitioner 作為 reference，FHIR 資料庫中務必先有以上資料，否則會報錯 400。

### 備註

FHIR 資料庫中，每筆資料都會有自己的 `id`，此 `id` 代表進入 FHIR 資料庫的順序。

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
