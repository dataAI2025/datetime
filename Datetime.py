from datetime import*

# Get current date and time
now = datetime.now()

# Extract components
day = now.day
month = now.month
year = now.year
hour = now.hour
minute = now.minute
timestamp = now.timestamp()

# Display results
print("Day:", day)
print("Month:", month)
print("Year:", year)
print("Hour:", hour)
print("Minute:", minute)
print("Timestamp:", timestamp)

formatted = now.strftime("%m/%d/%Y, %H:%M:%S")
print(formatted)

date_string = "5 December, 2019"
date_object = datetime.strptime(date_string, "%d %B, %Y")

print("date_object =", date_object)
#4. Calculate the time difference between now and new year.
today = datetime.now()
new_year = datetime(year= 2026, month=1, day= 1)
diff_time =  new_year -today
print("La différence est :",diff_time)
# 5. Calculating the Time Difference Between 1 January 1970 and Now
start  = datetime(1970,1,1)
difference_2 = today - start
print( "La difference de temps :", difference_2)