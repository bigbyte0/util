from datetime import datetime

WAKE_TIME_FILE = 'waketime.txt'

# Try reading the wake time from a file
wake_time = ''
with open(WAKE_TIME_FILE, 'r') as file:
    for line in file:
        try:
            wake_time = datetime.strptime(line, '%H:%M')
        except:
            pass

# Reading wake_time from the file failed
if wake_time == '':
    wake_time_input = input("Woke up at (hh:mm) > ")
    wake_time = datetime.strptime(wake_time_input, '%H:%M')

# Calculate the total time I've been awake
total_time = datetime.now() - wake_time

prod_time = input("Productive for (hh:mm) > ")
s_prod_time = prod_time.split(':')
prod_time_seconds = (int(s_prod_time[0]) * 60 + int(s_prod_time[1])) * 60

# Raw productivity ratio
prod_ratio = prod_time_seconds / total_time.seconds

# Format the productivity ratio so it looks nice on screen
prod_ratio_disp = round((prod_ratio)*100, 2)

print(f"\nProductivity Ratio:\t{prod_ratio_disp}%")

projected_prod_minutes = round((prod_ratio) * (16 * 60))
projected_prod_hours = projected_prod_minutes // 60
projected_prod_minutes = projected_prod_minutes % 60

print(f"\nProjected Work Time:\t{projected_prod_hours}h {projected_prod_minutes}m")