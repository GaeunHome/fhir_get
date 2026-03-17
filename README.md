# 取得 FHIR 資料庫的值

[![Python](https://img.shields.io/badge/Python-3-3776AB)](https://www.python.org/)
[![FHIR](https://img.shields.io/badge/FHIR-R4-E44D26)](https://www.hl7.org/fhir/)
[![Docker](https://img.shields.io/badge/Docker-Compose-2496ED)](https://www.docker.com/)

112學年度第1學期 [MI652L]「資訊管理專題」 - 取得FHIR資料庫的值

## 專案描述

透過 Python 從本地 FHIR 資料庫取得醫療資料，使用 Docker Compose 架設 FHIR 伺服器。

## 使用方式

### 不需使用公用伺服器

1. 參照 `fhir_db` 資料夾內的 `docker-compose.yml`，將 `8080` 此 port 當作 FHIR 資料庫。
2. 輸入 `http://localhost:8080/fhir`。

### 使用 Appointment 資料表

1. Appointment 的 participant，若是需要 Patient 或是 Practitioner 作為 reference，FHIR 資料庫中務必先有以上資料，否則會報錯 400。

### 備註

FHIR 資料庫中，每筆資料都會有自己的 `id`，此 `id` 代表進入 FHIR 資料庫的順序。

## 技術資訊

| 項目 | 說明 |
|------|------|
| **語言** | Python |
| **標準** | HL7 FHIR R4 |
| **容器化** | Docker Compose |
| **課程** | 資訊管理專題 (MI652L) |
| **學期** | 112學年度第1學期 |

## 專案結構

```
fhir_get/
├── test.py                 # FHIR 資料取得主程式
├── fhir_db/
│   └── docker-compose.yml  # FHIR 伺服器容器設定
├── .gitignore
└── README.md
```

## 快速開始

```bash
# 啟動 FHIR 伺服器
cd fhir_db
docker-compose up -d

# 執行取值程式
cd ..
python test.py
```
