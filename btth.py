import random

year_birth=int(input("mời bạn nhập năm sinh :"))
random_number=random.randint(100,999)
patient_id= 'BN'+str(year_birth)+str(random_number)

name=input('tên bệnh nhân:')
gender=input('giới tính :')
year_birth=int(input('năm sinh:'))
phone_number=input('số điện thoại :')
email=input('email :')
symptom=input('triệu chứng: ')
wealthy=float(input('chi phí'))

print('-- THẺ BỆNH NHÂN--')
print('mã  bệnh nhân:', patient_id)
print('tên bệnh nhân:',name, type(name))
print('giới tính:',gender,type(gender))
print('năm sinh:',year_birth,type(year_birth))
print('số điện thoại:',phone_number,type(phone_number))         
print('email:',email,type(email))
print('triệu chứng:',symptom,type(symptom))
print('chi phí:',wealthy,type(wealthy))
