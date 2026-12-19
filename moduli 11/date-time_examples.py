import datetime

current_datetime = datetime.datetime.now()

print("Year: ", current_datetime.year)
print("Month: ", current_datetime.month)
print("Day: ", current_datetime.day)
print("Hour: ", current_datetime.hour)
print("Minute: ", current_datetime.minute)
print("Second: ", current_datetime.second)
print("Microsecond: ", current_datetime.microsecond)

current_date = datetime.datetime.now().date()

print("Year: ", current_date.year)
print("Month: ", current_date.month)
print("Day: ", current_date.day)


current_time = datetime.datetime.now().time()

print("Hour: ", current_time.hour)
print("Minute: ", current_time.minute)
print("Second: ", current_time.second)
print("Microsecond: ", current_time.microsecond)

specific_date = datetime.date(2026, 6, 9)
print(specific_date)

specific_time = datetime.time(12, 30, 0)

specific_datetime = datetime.datetime(2025, 1, 1, 14, 30, 0)

formatted_date = specific_datetime.strftime('%Y-%m-%d %H-%M-%S')
print(formatted_date)

duration = datetime.timedelta(days=5, hours=3)

new_date = current_date + duration
print(new_date)

previous_date = current_date - duration
print(previous_date)


utc_time = datetime.datetime.now(datetime.timezone.utc)
print("Current UTC time:", utc_time)

custom_offset = datetime.timedelta(hours=3)

custom_time = utc_time.replace(tzinfo=datetime.timezone(custom_offset))
print("Current time in custom time zone (UTC+3): ", custom_time)

