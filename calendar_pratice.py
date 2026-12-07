import calendar

monthly_calendar = calendar.monthcalendar(2026,12)

month_calendar = calendar.month(2026,12)


weekoffs = 0
for week in monthly_calendar:
    for index,day in enumerate(week):
        try:
            if day != 0 and index in [calendar.SATURDAY, calendar.SUNDAY]:
                weekoffs += 1
        except AttributeError:
            print(f"Invalid day: {day}")   

print(f"Total number of week offs in December 2026: {weekoffs}")