import smtplib
from random import *
from account import *
from email.message import EmailMessage

names =  ["권유현", "정태경", "카리나", "황희찬", "이강인", "윈터", "손흥민", "김채원", "장원영", "김민재", "카즈하", "사쿠라", "황인범", "하니", "페이커"]
genders = ["남성", "남성", "여성", "남성", "남성", "여성", "남성", "여성", "여성", "남성", "여성", "여성", "남성", "여성", "남성"]


with smtplib.SMTP("smtp.gmail.com", 587) as smtp:
  smtp.ehlo()
  smtp.starttls()
  smtp.login(EMAIL_ADDRESS, EMAIL_PASSWD)

  for name, gender in zip(names, genders):
    age = randint(20, 25)

    msg = EmailMessage()
    msg['Subject'] = "축제 도우미 신청"
    msg["From"] = EMAIL_ADDRESS
    msg["To"] = "cadry238@gmail.com"

    content = "/".join([name, gender, str(age), str(randint(1000, 9999))])
    msg.set_content(content)
    smtp.send_message(msg)

    print(name + "님이 축제 도우미 신청 계정으로 메일 발송 완료")