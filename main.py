from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import smtplib
import os
from dotenv import load_dotenv

def main():
    load_dotenv()
    
    server = smtplib.SMTP_SSL("smtp.gmail.com", 465)
    
    email = os.getenv("email")
    password = os.getenv("password")
    TOKEN = os.getenv("TOKEN")

    server.login(email, password)

    msg = MIMEMultipart()
    msg["From"] = email
    msg["To"] = email
    msg["Subject"] = "Тестовое письмо"
    
    in_progress_modules = ["Основы Python"]
    completed_modules = [
    "Python введение", 
    "Python введение.Продолжение", 
    "Web Разрабока(HTML/CSS).Продолжение", 
    "Продвинутая вёрстка(HTML/CSS)"
    ]
    
    study_time = "4года"
    
    answer = input("Есть у вас пройденные модули?(да/нет): ").lower().strip()
    
    if "да" in answer:
        text = f"""Привет Мама(Папа), я занимаюсь в школе третье место уже {study_time}.
В процессе я выполнил модули: {", ".join(completed_modules)}! 
Сейчас я работаю над модулями {", ".join(in_progress_modules)}. 
Обучение мне нравится, я получил море знаний!"""
    elif "нет" in answer:
        text = f"""Привет Мама(Папа), я занимаюсь в школе третье место уже {study_time}. 
    Сейчас я работаю над модулями {in_progress_modules}.
     Пока что я улучшаю свои навыки и узнаю много нового!"""
    else:
        print("Ваш ответ мне непонятен... Отправляем сообщение с вашим прогрессом!")
        text = f"""Привет Мама(Папа), я занимаюсь в школе третье место уже {study_time}. 
    Сейчас я работаю над модулями {in_progress_modules}.
     Пока что я улучшаю свои навыки и узнаю много нового!"""

    msg.attach(MIMEText(text,"plain"))
    print(msg.as_string())

    server.sendmail(email, email, msg.as_string())
    print("Сообщение успешно отправлено!")
    server.quit()

if __name__ == "__main__":
    main()