import requests

def read_fhir_appointments():
    url = "http://localhost:8080/fhir/Appointment"  # 替換成FHIR Appointment數據URL
    has_appointment = False

    # 搜尋結果會分頁，依 Bundle 的 link 中 relation 為 next 的網址一路讀到最後一頁
    while url:
        response = requests.get(url)
        fhir_data = response.json()

        # 獲得FHIR Appointment數據中的值（沒有資料時 Bundle 不含 entry；description 等欄位為選填）
        for entry in fhir_data.get('entry', []):
            has_appointment = True
            appointment_description = entry['resource'].get('description')
            appointment_start = entry['resource'].get('start')
            appointment_end = entry['resource'].get('end')
            participant_actor_reference = entry['resource']['participant'][0].get('actor', {}).get('reference')

            # 印出所有Appointment
            print("Appointment Description:", appointment_description)
            print("Appointment Start:", appointment_start)
            print("Appointment End:", appointment_end)
            print("Participant Actor Reference:", participant_actor_reference)
            print("-----------------------------------------------")

        url = next((link['url'] for link in fhir_data.get('link', []) if link.get('relation') == 'next'), None)

    if not has_appointment:
        print("FHIR 資料庫中沒有 Appointment 資料")

# 執行讀取FHIR Appointment數據的函式
read_fhir_appointments()
