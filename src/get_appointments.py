import requests

def read_fhir_appointments():
    url = "http://localhost:8080/fhir/Appointment"  # 替換成FHIR Appointment數據URL
    response = requests.get(url)
    fhir_data = response.json()

    # 獲得FHIR Appointment數據中的值（沒有資料時 Bundle 不含 entry；description 等欄位為選填）
    if 'entry' not in fhir_data:
        print("FHIR 資料庫中沒有 Appointment 資料")
    for entry in fhir_data.get('entry', []):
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

# 執行讀取FHIR Appointment數據的函式
read_fhir_appointments()
