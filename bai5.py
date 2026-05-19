patient_name = input("Nhập họ và tên : ")
patient_age = int(input("Nhập tuổi : "))
spo2_level = float(input("Nhập nồng độ oxy trong máu : "))
heart_rate = int(input("Nhập nhịp tim (nhịp/phút) : "))
has_insurance = input("Có thẻ bảo hiểm y tế không (yes/no) ?  ")

if spo2_level < 90 or heart_rate > 120 :
    traffic_flow = "Báo động ĐỎ (Cấp cứu khẩn)"
elif (spo2_level >= 90 and spo2_level < 95) or (heart_rate > 100 or heart_rate < 120) :
    traffic_flow = "Báo động VÀNG (Theo dõi sát)"
else :
    traffic_flow = "XANH (Khám thường)"
    
hospital_fees = 500000

if patient_age < 6 or patient_age > 80 :
    hospital_fees = 0
elif has_insurance.lower() == 'yes' :
    hospital_fees = 250000
else :
    hospital_fees = 500000
    
print("\n --- Phiếu Khám Bệnh Điện Tử--- \n ")
print(f"Họ và tên : {patient_name}")
print(f"Tuổi : {patient_age}")
print(f"Nồng độ oxy trong máu : {spo2_level}")
print(f"Nhịp tim : {heart_rate}")
print(f"Thẻ bảo hiểm ý tế : {has_insurance}")
print(f"Phân luồng nổi bật : {traffic_flow}")
print(f"Viện phí : {hospital_fees}")

print("\n --- Log hệ thống --- \n")
print(f"patient_name : {type(patient_name)}")
print(f"patient_age : {type(patient_age)}")
print(f"spo2_level : {type(spo2_level)}")
print(f"heart_rate : {type(heart_rate)}")

