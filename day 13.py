# # # # # import datetime as dt
# # # # # print(dt.datetime.now())
# # # # # print(dt.date.today())
# # # # # td=dt.date.today()

# # # # # print(td.year)
# # # # # print(td.month)
# # # # # print(td.day)

# # # # import time

# # # # print(time.localtime())

# # # # # print('start')
# # # # # time.sleep(10)
# # # # # print('end')


# # # # import csv

# # # # with open("employee_data.csv", "w", newline="") as f:
# # # #     writer = csv.writer(f)
# # # #     writer.writerow(["Name", "Age", "Department"])
# # # #     writer.writerow(["nithin", 25, "HR"])
# # # #     writer.writerow(["hari", 30, "Finance"])
# # # #     writer.writerow(["rahul", 28, "IT"])

# # # # print("Employee Data Written Successfully!")

# # # # print("Reading employee_data.csv...")
# # # # with open("employee_data.csv", "r") as f:
# # # #     reader = csv.reader(f)
# # # #     for row in reader:
# # # #         print(row)


# # # # data = [
# # # #     {"Name": "Theerthesh", "Age": 21, "Department": "computer"},
# # # #     {"Name": "rithesh", "Age": 19, "Department": "Electronics"},
# # # # ]

# # # # with open("employee_dict.csv", "w", newline="") as f:
# # # #     fieldnames = ["Name", "Age", "Department"]
# # # #     writer = csv.DictWriter(f, fieldnames=fieldnames)
# # # #     writer.writeheader()
# # # #     writer.writerows(data)

# # # # print("Dictionary CSV file created successfully!")


# # # from datetime import datetime

# # # now = datetime.now()

# # # print("System Date:", now.date())
# # # print("System Time:", now.time().strftime("%H:%M:%S"))
# # # print("Year:", now.year)
# # # print("Month:", now.month)
# # # print("Day:", now.day)
# # # print("Formatted Date & Time:", now.strftime("%Y-%m-%d %H:%M:%S"))


# # import time

# # print("Current Timestamp:", time.time())
# # print("Readable Time:", time.ctime())

# # print("Waiting for 2 seconds...")
# # time.sleep(2)

# # print("Continuing execution...")


# import zipfile
# import tarfile

# with zipfile.ZipFile("backup.zip", "w") as z:
#     z.write("employee_data.csv")
#     z.write("employee_dict.csv")

# with tarfile.open("backup.tar.gz", "w:gz") as t:
#     t.add("employee_data.csv")
#     t.add("employee_dict.csv")

# print("Files inside backup.zip:")
# with zipfile.ZipFile("backup.zip", "r") as z:
#     print(z.namelist())

# print("Files inside backup.tar.gz:")
# with tarfile.open("backup.tar.gz", "r:gz") as t:
#     print(t.getnames())

# print("Backup completed successfully!")



import threading
import time

def backup_task():
    for _ in range(3):
        print("Backup running in background...")
        time.sleep(2)

t = threading.Thread(target=backup_task)
t.start()

print("Main program continues working...")
t.join()

print("Main thread finished!")
print("Program Completed Successfully!")
