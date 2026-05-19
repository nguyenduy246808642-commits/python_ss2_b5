# patient_name Họ và tên bệnh nhân str
# patient_age Tuổi bệnh nhân int
# spo2_level Nồng độ oxy trong máu float
# heart_rate Nhịp tim int
# has_insurance BHYT str

# Bắt đầu chương trình

# Hiển thị tiêu đề hệ thống Kiosk

# Nhập patient_name
# Nhập patient_age
# Nhập spo2_level
# Nhập heart_rate
# Nhập has_insurance

# -------------------------
# PHÂN LUỒNG Y KHOA
# -------------------------

# Nếu spo2_level < 90 HOẶC heart_rate > 120
#     triage_level = "BÁO ĐỘNG ĐỎ - CẤP CỨU KHẨN"

# Ngược lại nếu:
#     spo2_level từ 90 đến 95
#     HOẶC
#     heart_rate từ 100 đến 120

#     triage_level = "BÁO ĐỘNG VÀNG - THEO DÕI SÁT"

# Ngược lại
#     triage_level = "XANH - KHÁM THƯỜNG"

# -------------------------
# TÍNH VIỆN PHÍ
# -------------------------

# base_fee = 500000

# Nếu patient_age < 6 HOẶC patient_age >= 80
#     hospital_fee = 0

# Ngược lại nếu has_insurance == "yes"
#     hospital_fee = 250000

# Ngược lại
#     hospital_fee = 500000

# =========================================================
# KIOSK PHAN LUONG TU PHUC VU - BENH VIEN
# =========================================================

# =========================================================
# NHAP THONG TIN BENH NHAN
# =========================================================


patient_name = input(
    "Nhap ho va ten benh nhan (Vi du: Nguyen Van A): "
)

patient_age = int(input(
    "Nhap tuoi benh nhan (Vi du: 25): "
))

spo2_level = float(input(
    "Nhap chi so SpO2 (%) (Vi du: 97): "
))

heart_rate = int(input(
    "Nhap nhip tim (nhip/phut) (Vi du: 80): "
))

has_insurance = input(
    "Ban co the BHYT khong? (Vui long chi go 'yes' hoac 'no'): "
).lower()


if spo2_level < 90 or heart_rate > 120:
    triage_level = "BAO DONG DO - CAP CUU KHAN"

elif (90 <= spo2_level <= 95) or (100 <= heart_rate <= 120):
    triage_level = "BAO DONG VANG - THEO DOI SAT"

else:
    triage_level = "XANH - KHAM THUONG"

base_fee = 500000

if patient_age < 6 or patient_age >= 80:
    hospital_fee = 0

elif has_insurance == "yes":
    hospital_fee = base_fee * 0.5
else:
    hospital_fee = base_fee


print("\nPHIEU KHAM BENH DIEN TU")
print("Ho va ten:", patient_name)
print("Tuoi:", patient_age)
print("SpO2:", spo2_level)
print("Nhip tim:", heart_rate)
print("BHYT:", has_insurance)
print("Phan luong:", triage_level)
print("Tam ung vien phi:", f"{hospital_fee:,.0f}", "VND")

print("\nLOG HE THONG")

print("patient_name =", patient_name)
print(type(patient_name))

print("patient_age =", patient_age)
print(type(patient_age))

print("spo2_level =", spo2_level)
print(type(spo2_level))

print("heart_rate =", heart_rate)
print(type(heart_rate))

print("has_insurance =", has_insurance)
print(type(has_insurance))

print("hospital_fee =", hospital_fee)
print(type(hospital_fee))