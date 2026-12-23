import datetime
today_date=datetime.date.today()
current_time =datetime.datetime.now().time()
current=datetime.datetime.now()
print("Today's Date :",today_date)
print("Current Time :",current_time)
print("Current Month :",current.strftime("%B"))
print("Current Time in 24hr :",current.strftime("%H:%M:%S"))
