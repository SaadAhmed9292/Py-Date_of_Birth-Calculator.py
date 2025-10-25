from datetime import date, datetime

dob_input = input("Enter your Date of Birth (YYYY-MM-DD): ")

dob = datetime.strptime(dob_input, "%Y-%m-%d").date()

today = date.today()

age_years = today.year - dob.year

if (today.month, today.day) < (dob.month, dob.day):
    age_years -= 1

months = today.month - dob.month
days = today.day - dob.day

if days < 0:
    months -= 1
    
    prev_month = (today.month - 1) or 12
    prev_year = today.year if today.month != 1 else today.year - 1
    days_in_prev_month = (date(prev_year, prev_month % 12 + 1, 1) - date(prev_year, prev_month, 1)).days
    days += days_in_prev_month

if months < 0:
    months += 12

print(f"\nYou are {age_years} years old.")
print(f"You are {age_years} years, {months} months, and {days} days old.")