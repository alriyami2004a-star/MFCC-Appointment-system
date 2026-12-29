appointments = [
    ("Dr. Sara", "10:00"),
    ("Dr. Mona", "11:00"),
    ("Dr. Ali", "12:00")
]

doctor = "Dr. Sara"
requested_time = "10:00"
available = True

for appointment in appointments:
    if appointment[0] == doctor and appointment[1] == requested_time:
        available = False
        break

if available:
    print("Appointment booked successfully")
else:
    print("This appointment time is unavailable")
