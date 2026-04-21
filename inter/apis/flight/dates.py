from datetime import datetime, timedelta

class Dates:
    def in_six_months(self):
        today = datetime.today() 
        current_day = today + timedelta(weeks=1) 
        final_date = current_day + timedelta(days=1)
        dates = []

        while current_day <= final_date:
            dates.append(current_day.strftime(f'%Y-%m-%d'))
            current_day += timedelta(days=1)
        return dates
    
