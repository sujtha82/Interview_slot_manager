# In-memory interview slots
# Each slot is a dict with time and booked status
# In-memory interview slots
slots = [
    {"time": "10:00 AM", "booked": False, "candidate": None},
    {"time": "11:00 AM", "booked": False, "candidate": None},
    {"time": "2:00 PM", "booked": False, "candidate": None},
    {"time": "3:00 PM", "booked": False, "candidate": None}
]

def get_available_slots():
    return [s for s in slots if not s["booked"]]

def book_slot(candidate, time):
    for s in slots:
        if s["time"] == time and not s["booked"]:
            s["booked"] = True
            s["candidate"] = candidate
            return True
    return False

"""# backend/slots.py (corrected version)
# In-memory interview slots
# Each slot is a dict with time and booked status

slots = [
    {"time": "10:00 AM", "booked": False, "candidate": None},
    {"time": "11:00 AM", "booked": False, "candidate": None},
    {"time": "2:00 PM", "booked": False, "candidate": None},
    {"time": "3:00 PM", "booked": False, "candidate": None}
]

def get_available_slots():
    return [s for s in slots if not s["booked"]]

def book_slot(candidate, time):
    for s in slots:
        if s["time"] == time and not s["booked"]:
            s["booked"] = True
            s["candidate"] = candidate
            return True
    return False"""