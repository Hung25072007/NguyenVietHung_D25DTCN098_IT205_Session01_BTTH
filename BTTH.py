import random

patient_name = input("Nhập tên bệnh nhân: ")
gender = input ("nhập giới tính: " )
birth_year = int(input("nhập năm sinh: " ))
phone_number = input("nhập số điện thoại: ")
email = input("nhập email: ")
initial_symtoms = input("nhập triệu chứng: ")
examination_cost = float(input("nhập chi phí khám: "))

random_number = random.randint(100,999)
patient_code = "BN" + str(birth_year) + str(random_number)

print("\n---Thẻ bệnh nhân---")
print("Mã bệnh nhân: ",patient_code)
print("Tên: ", patient_name,type(patient_name))
print("Giới tính: ", gender,type(gender))
print("Năm sinh: ", birth_year,type(birth_year))
print("Số điện thoại: ",phone_number,type(phone_number))
print("Email: ",email,type(email))
print("Triệu chứng: ", initial_symtoms,type(initial_symtoms))
print("Chi phí: ", examination_cost,type(examination_cost))