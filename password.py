import string
import random



s1 = list(string.ascii_lowercase)
s2 = list(string.ascii_uppercase)
s3 = list(string.digits)
s4 = list(string.punctuation)

charachters_number = input("how many charchters for the password?:")

while True:
  try:
    charachters_number = int(charachters_number)
    if charachters_number < 6 :
      print("you need at least 6 charachters")
      charachters_number = input("please enter the number again")
    else:
        break
  except:
      print("please enter numbers only")
      charachters_number = input("how many charachters for the password")

random.shuffle(s1)
random.shuffle(s2)
random.shuffle(s3)
random.shuffle(s4)

part1 = round(charachters_number * 30/100)
part2 = round(charachters_number * 20/100)

password = []

for i in range(part1):
  password.append(s1[i])
  password.append(s2[i])

for i in range(part2):
  password.append(s3[i])
  password.append(s4[i])

random.shuffle(password)
password = "".join(password[0:])

print(password)

