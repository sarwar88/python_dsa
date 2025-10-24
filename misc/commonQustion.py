
from datetime import datetime,timedelta

def delta_busy_day(date1,date2):
     # Convert string to datetime object
     start = datetime.strptime(date1, "%Y-%m-%d")
     end = datetime.strptime(date2, "%Y-%m-%d")

     if start > end :
          start ,end = end,start

     business_day = 0

     while start <= end:
          if start.weekday() < 5:
               business_day += 1
          start += timedelta(days=1)
     return business_day


if __name__ == "__main__":
     print(delta_busy_day("2021-01-31", "2021-02-18"))  # Output: 14