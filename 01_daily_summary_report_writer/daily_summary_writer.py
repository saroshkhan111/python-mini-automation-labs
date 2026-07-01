# Create a Python program that writes this report into a file named daily_summary.txt:

# Expected output: Content
# Daily Summary Report
# Student: Sara
# Lessons Completed: 3
# Status: Good

#create variables
report_title = "Daily Summary Report"
student_name = "Sara"
lessons_completed = 3
status = "Good"


#write file
with open("daily_summary.txt", "w") as summary_file:
    print(report_title, file=summary_file)
    print("Student:", student_name, file=summary_file)

    print("Lessons Completed:", lessons_completed, file=summary_file)
    print("Status:", status, file=summary_file)


