student_name = input("Enter your name: ")
file_count = int(input("Enter number of files: "))
average_size_mb = float(input("Enter average file size in MB: "))
upload_speed_mbps = float(input("Enter upload speed in Mbps: "))
backup_files=int(input("Number of copies"))
 
total_mb = file_count * average_size_mb
total_gb = total_mb / 1024
total_megabits = total_mb * 8
transfer_seconds = total_megabits / upload_speed_mbps
transfer_minutes = transfer_seconds / 60
 
print("Student:", student_name)
print("Total storage (MB):", total_mb)
print("Approx. total storage (GB):", total_gb)
print("Ideal transfer time (seconds):", transfer_seconds)
print("Ideal transfer time (minutes):", transfer_minutes)
total_mb = file_count * average_size_mb*backup_files
total_gb = total_mb / 1024
total_megabits = total_mb * 9
transfer_seconds = total_megabits / upload_speed_mbps
transfer_minutes = transfer_seconds / 60
transfer_hours=transfer_minutes/60
 
print("Student:", student_name)
print("Total storage (MB) for backup files:", total_mb)
print("Approx. total storage (GB) for backup files:", total_gb)
print("Ideal transfer time (seconds) for backup files:", transfer_seconds)
print("Ideal transfer time (minutes) for backup files:", transfer_minutes)
print("Ideal transfer time (hours) for backup files:", transfer_hours)