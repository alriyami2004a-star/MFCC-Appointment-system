appointments = [
    ("Dr. Sara", "2026-12-29", "10:00"),
    ("Dr. Mona", "2026-12-29", "11:00"),
    ("Dr. Ali", "2026-12-29", "12:00")
]

doctor = "Dr. Sara"
requested_date = "2026-12-29"
requested_time = "10:00"

available = True

for appointment in appointments:
    if (appointment[0] == doctor and
        appointment[1] == requested_date and
        appointment[2] == requested_time):
        available = False
        break

if available:
    print("Appointment booked successfully")
else:
    print("This appointment time is unavailable")
    
print("Version 2: Appointment date validation added")
