import jdatetime

# List of official holidays in the year 1403
holidays = [
    "14031122","14031125", "14031229", "14040102", "14040103","14040104","14040111","14040112", "14040113","1404314","14040324",
    "14040414","14040415", "14040602","14040610","14040619","14040903", "14041013", "14041027","14041115","14041122","14041220",
    "14050101","14050102","14050103","14050104","14050112","14050125","14050513","14050521","14050609","14050823","14051002",
    "14051104","14051210","14051219","14051229"
]

def is_working_day(date):
    # Check if the date is not a holiday or a Thursday (4) or Friday (5)
    if date.strftime("%Y%m%d") in holidays or date.weekday() in [4, 5]:
        return False
    return True

def add_working_days(start_date, days_to_add):
    current_date = start_date
    added_days = 0
    # If the start date is a holiday, move to the next day
    while not is_working_day(current_date):
        current_date += jdatetime.timedelta(days=1)
    while added_days < days_to_add:
        current_date += jdatetime.timedelta(days=1)
        if is_working_day(current_date):
            added_days += 1
    return current_date

def get_formatted_date(date):
    return date.strftime("%Y/%m/%d")

def main():
    while True:
        start_date_input = input("Enter the start date in the format yyyymmdd: ")
        days_to_add = int(input("Enter the number of working days to add: "))

        try:
            start_date = jdatetime.datetime.strptime(start_date_input, "%Y%m%d")
        except ValueError:
            print("Invalid date format. Please enter the date in yyyymmdd format.")
            continue

        end_date = add_working_days(start_date, days_to_add)

        formatted_end_date = get_formatted_date(end_date)

        # Print the final date without any color
        print(f"The final date in Jalali calendar is: {formatted_end_date}")

        choice = input("Do you want to check another date? (yes/no): ").lower()
        if choice != 'yes':
            break

if __name__ == "__main__":
    main()
