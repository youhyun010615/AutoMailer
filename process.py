
import smtplib
from openpyxl import Workbook
from account import *
from imap_tools import MailBox
from email.message import EmailMessage

max_selected_person = 7 
applicant_list = []  

print("----지원자 메일을 조회합니다----")
with MailBox("imap.gmail.com", 993).login(EMAIL_ADDRESS, EMAIL_PASSWD, initial_folder="INBOX") as mailbox:
  index = 1 
  for msg in mailbox.fetch('(SENTSINCE 16-Jun-2025)'):
    if "축제 도우미 신청" in msg.subject:
      name, gender, age, phone = msg.text.strip().split("/")
      print("순번 : {} [ 닉네임 : {}, 성별 : {}, 나이 : {}, 전화번호 : {}]".format(index, name, gender, age, phone))
      applicant_list.append((msg, index, name, gender, age, phone))
      index += 1

print("----선정 및 탈락 이메일을 전송합니다---- ")
with smtplib.SMTP("smtp.gmail.com", 587) as smtp:
  smtp.ehlo()
  smtp.starttls()
  smtp.login(EMAIL_ADDRESS, EMAIL_PASSWD)

  for applicant in applicant_list:
    address = applicant[0].from_  
    index, name, gender, age, phone = applicant[1:]

    title = None
    content = None
    
    if index <= max_selected_person:
      title = "축제 도우미 신청에 선정되셨습니다"
      content = "{}님 축하드려요. {}번 째로 축제 도우미로 선정되셨습니다. 축제 도우미 신청 포스터에 나와있듯이 시간 지켜주시고 꼭 축제날에 신분증 지참해주세요! 그럼 축제날에 뵙겠습니다.".format(name, index)

    else:
      title = "인원이 마감되어 축제 도우미 선정에 탈락하셨습니다"
      content = "{}님 아쉽게도 이미 인원이 꽉 찼습니다. 혹시나 취소 인원이 발생하는 경우 연락드리겠습니다. (대기순번 {})".format(name, index - max_selected_person)  


    msg = EmailMessage()
    msg["Subject"] = title
    msg["From"] = EMAIL_ADDRESS
    msg["To"] = address
    msg.set_content(content)
    smtp.send_message(msg)
    print(name, "님에게 메일 발송 완료")

print("축제 도우미 선정자 명단 엑셀로 생성 완료")
wb = Workbook()
ws = wb.active
ws.append(["번호", "이름", "성별", "나이", "전화번호"])

for applicant in applicant_list[:max_selected_person]: 
  ws.append(applicant[1:])

wb.save("Festival_helper_list.xlsx")

print("작업이 완료 되었습니다.")
