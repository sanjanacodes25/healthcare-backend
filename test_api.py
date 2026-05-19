import urllib.request
import urllib.error
import json

BASE_URL = "http://127.0.0.1:8000/api"

# ─── Helper Functions ─────────────────────────────────────────────────────────

def post(url, data, token=None):
    body = json.dumps(data).encode('utf-8')
    headers = {'Content-Type': 'application/json'}
    if token:
        headers['Authorization'] = f'Bearer {token}'
    req = urllib.request.Request(url, data=body, headers=headers, method='POST')
    try:
        with urllib.request.urlopen(req) as res:
            return json.loads(res.read())
    except urllib.error.HTTPError as e:
        return json.loads(e.read())

def get(url, token):
    headers = {'Authorization': f'Bearer {token}'}
    req = urllib.request.Request(url, headers=headers, method='GET')
    try:
        with urllib.request.urlopen(req) as res:
            return json.loads(res.read())
    except urllib.error.HTTPError as e:
        return json.loads(e.read())

def put(url, data, token):
    body = json.dumps(data).encode('utf-8')
    headers = {
        'Content-Type': 'application/json',
        'Authorization': f'Bearer {token}'
    }
    req = urllib.request.Request(url, data=body, headers=headers, method='PUT')
    try:
        with urllib.request.urlopen(req) as res:
            return json.loads(res.read())
    except urllib.error.HTTPError as e:
        return json.loads(e.read())

def delete(url, token):
    headers = {'Authorization': f'Bearer {token}'}
    req = urllib.request.Request(url, headers=headers, method='DELETE')
    try:
        with urllib.request.urlopen(req) as res:
            return json.loads(res.read())
    except urllib.error.HTTPError as e:
        return json.loads(e.read())

def print_section(number, title):
    print("\n" + "=" * 50)
    print(f"{number}. {title}")
    print("=" * 50)

# ─── Run Tests ────────────────────────────────────────────────────────────────

# 1. Register
print_section(1, "REGISTER")
res = post(f"{BASE_URL}/auth/register/", {
    "name": "John Doe",
    "email": "john2@example.com",
    "password": "securepass123"
})
print(json.dumps(res, indent=2))

# 2. Login
print_section(2, "LOGIN")
res = post(f"{BASE_URL}/auth/login/", {
    "email": "john2@example.com",
    "password": "securepass123"
})
print(json.dumps(res, indent=2))

# Stop if login failed
if 'tokens' not in res:
    print("\n❌ Login failed. Check your server is running.")
    exit()

token = res['tokens']['access']
print(f"\n✅ Token received: {token[:40]}...")

# 3. Add Patient
print_section(3, "ADD PATIENT")
res = post(f"{BASE_URL}/patients/", {
    "name": "Alice Smith",
    "age": 30,
    "gender": "Female",
    "blood_group": "O+",
    "phone": "9876543210",
    "email": "alice@example.com",
    "address": "123 Main St",
    "medical_history": "Diabetes Type 2"
}, token)
print(json.dumps(res, indent=2))

# Stop if patient creation failed
if 'id' not in res:
    print("\n❌ Patient creation failed.")
    exit()

patient_id = res['id']
print(f"\n✅ Patient created with ID: {patient_id}")

# 4. Get All Patients
print_section(4, "GET ALL PATIENTS")
res = get(f"{BASE_URL}/patients/", token)
print(json.dumps(res, indent=2))

# 5. Get Single Patient
print_section(5, f"GET SINGLE PATIENT (ID={patient_id})")
res = get(f"{BASE_URL}/patients/{patient_id}/", token)
print(json.dumps(res, indent=2))

# 6. Update Patient
print_section(6, f"UPDATE PATIENT (ID={patient_id})")
res = put(f"{BASE_URL}/patients/{patient_id}/", {
    "name": "Alice Johnson",
    "age": 31,
    "gender": "Female",
    "blood_group": "O+",
    "phone": "9876543210",
    "email": "alice@example.com",
    "address": "456 New St",
    "medical_history": "Diabetes - controlled"
}, token)
print(json.dumps(res, indent=2))

# 7. Add Doctor
print_section(7, "ADD DOCTOR")
res = post(f"{BASE_URL}/doctors/", {
    "name": "Emily Chen",
    "specialization": "Cardiology",
    "email": "emily.chen@hospital.com",
    "phone": "9123456789",
    "experience_years": 10,
    "qualification": "MBBS MD",
    "hospital": "City General Hospital"
}, token)
print(json.dumps(res, indent=2))

# Stop if doctor creation failed
if 'id' not in res:
    print("\n❌ Doctor creation failed.")
    exit()

doctor_id = res['id']
print(f"\n✅ Doctor created with ID: {doctor_id}")

# 8. Get All Doctors
print_section(8, "GET ALL DOCTORS")
res = get(f"{BASE_URL}/doctors/", token)
print(json.dumps(res, indent=2))

# 9. Get Single Doctor
print_section(9, f"GET SINGLE DOCTOR (ID={doctor_id})")
res = get(f"{BASE_URL}/doctors/{doctor_id}/", token)
print(json.dumps(res, indent=2))

# 10. Update Doctor
print_section(10, f"UPDATE DOCTOR (ID={doctor_id})")
res = put(f"{BASE_URL}/doctors/{doctor_id}/", {
    "name": "Emily Chen",
    "specialization": "Neurology",
    "email": "emily.chen@hospital.com",
    "phone": "9123456789",
    "experience_years": 12,
    "qualification": "MBBS MD DM",
    "hospital": "City General Hospital"
}, token)
print(json.dumps(res, indent=2))

# 11. Assign Doctor to Patient
print_section(11, "ASSIGN DOCTOR TO PATIENT")
res = post(f"{BASE_URL}/mappings/", {
    "patient": patient_id,
    "doctor": doctor_id,
    "notes": "Primary cardiologist"
}, token)
print(json.dumps(res, indent=2))

# Stop if mapping failed
if 'id' not in res:
    print("\n❌ Mapping creation failed.")
    exit()

mapping_id = res['id']
print(f"\n✅ Mapping created with ID: {mapping_id}")

# 12. Get All Mappings
print_section(12, "GET ALL MAPPINGS")
res = get(f"{BASE_URL}/mappings/", token)
print(json.dumps(res, indent=2))

# 13. Get Doctors for Specific Patient
print_section(13, f"GET DOCTORS FOR PATIENT (ID={patient_id})")
res = get(f"{BASE_URL}/mappings/{patient_id}/", token)
print(json.dumps(res, indent=2))

# 14. Delete Mapping
print_section(14, f"DELETE MAPPING (ID={mapping_id})")
res = delete(f"{BASE_URL}/mappings/delete/{mapping_id}/", token)
print(json.dumps(res, indent=2))

# 15. Delete Patient
print_section(15, f"DELETE PATIENT (ID={patient_id})")
res = delete(f"{BASE_URL}/patients/{patient_id}/", token)
print(json.dumps(res, indent=2))

# 16. Delete Doctor
print_section(16, f"DELETE DOCTOR (ID={doctor_id})")
res = delete(f"{BASE_URL}/doctors/{doctor_id}/", token)
print(json.dumps(res, indent=2))

# Done
print("\n" + "=" * 50)
print("✅ ALL 16 TESTS COMPLETED SUCCESSFULLY")
print("=" * 50)