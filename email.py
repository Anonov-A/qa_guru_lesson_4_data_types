import datetime
import math

# 1. Создайте словарь email, который содержит поля:
# "subject" (тема письма), "from" (адрес отправителя), "to" (адрес получателя), "body" (текст письма).

email = {
    "subject": "  Quarterly Report  ",
    "from": "  Alice.Cooper@Company.ru ",
    "to": "   bob_smith@Gmail.com   ",
    "body": "Hello Bob,\n\tHere is the quarterly report.\n\tPlease review and let me know your feedback.\n\nBest,\nAlice",
}

# 2. Добавьте дату отправки: создайте переменную send_date как текущую дату в формате YYYY-MM-DD
# Запишите её в email["date"].

send_date = datetime.datetime.now().strftime("%Y-%m-%d")
email["date"] = send_date


# 3. Нормализуйте e-mail адреса отправителя и получателя:
# приведите к нижнему регистру и уберите пробелы по краям.
# Запишите обратно в email["from"] и email["to"].

email["from"] = email[ "from"].strip().lower()
email["to"] = email["to"].strip().lower()


# 4. Извлеките логин и домен отправителя в две переменные login и domain

sender = email["from"]
login, domain = sender.split("@")

# 5. Создайте сокращённую версию текста: возьмите первые 10 символов email["body"] и добавьте многоточие "..."
# Сохраните в новый ключ словаря: email["short_body"]

email["short_body"] = email["body"][:10] + "..."

# 6. Списки доменов: создайте список личных доменов

personal_domain = [
    "gmail.com",
    "list.ru",
    "yahoo.com",
    "outlook.com",
    "hotmail.com",
    "icloud.com",
    "yandex.ru",
    "mail.ru",
    "list.ru",
    "bk.ru",
    "inbox.ru",
    "company.ru",
]

# список корпоративных доменов, с учетом того что там должны быть только уникальные значение

corporate_domain = [
    "company.ru",
    "corporation.com",
    "university.edu",
    "organization.org",
    "company.ru",
    "business.net",
]

# 7. Проверьте что в списке личных и корпоративных доменов нет пересечений:
# ни один домен не должен входить в оба списка одновременно.

intersection = set(personal_domain) & set(corporate_domain)

# 8. Проверьте «корпоративность» отправителя:
# создайте булеву переменную is_corporate,
# равную результату проверки вхождения домена отправителя в список корпоративных доменов.

is_corporate = domain in corporate_domain

# 9. Соберите «чистый» текст сообщения без табов и переводов строк: замените "\t" и "\n" на пробел.
# Сохраните в email["clean_body"].

email["clean_body"] = email["body"].replace("\n", " ").replace("\t", " ")

# 10. Сформируйте текст отправленного письма многострочной f-строкой и сохраните в email["sent_text"]:

email[
    "sent_text"
] = f"""Кому: {email['to']}, от {email['from']}
Тема: {email['subject'].strip()}, дата {email['date']}
{email['clean_body']}"""

# 11. Рассчитайте количество страниц печати для email["sent_text"], если на 1 страницу помещается 500 символов.
# Сохраните результат в переменную pages. Значение должно быть округленно в большую сторону

pages = math.ceil(len(email["sent_text"]) / 500)

# 12. Проверьте пустоту темы и тела письма:
# создайте переменные is_subject_empty, is_body_empty
# в котором будет храниться что тема письма содержит данные

is_subject_empty = len(email["subject"].strip()) == 0
is_body_empty = len(email["body"].strip()) == 0

# 13. Создайте «маску» e-mail отправителя: первые 2 символа логина + "***@" + домен.
# Запишите в email["masked_from"].

masked_login = login[:2] + "***"
email["masked_from"] = masked_login + "@" + domain

# 14. Удалите из списка личных доменов значения "list.ru" и "bk.ru"

personal_domain = [
    domain for domain in personal_domain if domain not in ["list.ru", "bk.ru"]
]

print(email)
print("Личные домены:", personal_domain)
print("Корпоративные домены:", corporate_domain)
if intersection:
    print("Найдены пересечения доменов:", list(intersection))
else:
    print("Пересечений доменов нет - все домены уникальны для своих категорий")
print(email["sent_text"])
print(f"Количество страниц для печати: {pages}")
print(f"Тема письма пустая: {is_subject_empty}")
print(f"Тело письма пустое: {is_body_empty}")
print(f"Исходный email: {email['from']}")
print(f"Замаскированный email: {email['masked_from']}")
print("Обновленный список личных доменов:", personal_domain)
