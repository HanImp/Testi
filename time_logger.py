import time
import datetime

# File to save the time logs
log_file = 'time_logs.txt'

# Loop to capture the current time every minute
while True:
    # Get the current UTC time
    current_time = datetime.datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')
    
    # Append the current time to the log file
    with open(log_file, 'a') as f:
        f.write(current_time + '\n')
    
    # Wait for one minute before capturing the time again
    time.sleep(60)