import mysql.connector

# الاتصال بقاعدة البيانات
db = mysql.connector.connect(
    host="localhost",
    user="USERNAME",
    password="PASSWORD",
    database="it_asset_management"
)

cursor = db.cursor()

# --- إدارة الموظفين ---

# هالدالة عشان تضيف موظف جديد وتدخل بياناته بقاعدة البيانات
def add_employee():
    employee_id = input("Employee ID: ")
    employee_name = input("Employee Name: ")
    department = input("Department: ")
    job_title = input("Job Title: ")
    phone = input("Phone: ")
    email = input("Email: ")

    sql = """
    INSERT INTO employees 
    (employee_id, employee_name, department, job_title, phone, email)
    VALUES (%s, %s, %s, %s, %s, %s) """

    values = (
        employee_id,
        employee_name,
        department,
        job_title, 
        phone,
        email   
    )

    cursor.execute(sql, values)
    db.commit()


# هالدالة تطبع لك وتعرض كل الموظفين الموجودين عندك في النظام
def view_employee():
    cursor.execute("SELECT * FROM employees")
    employees = cursor.fetchall()

    for i in employees:
        print(f"====== ID {i[0]} ====== ")
        print(f"Employee Name: {i[1]}")
        print(f"Department   : {i[2]}")
        print(f"Job Title    : {i[3]}")
        print(f"Phone        : {i[4]}")
        print(f"Email        : {i[5]}")
        print(f"====================== ")


# هالدالة تعدل بيانات موظف معين بعد ما تختار وش الشي اللي تبي تغيره
def update_employee():
    employee_id = input("Enter Employee ID: ")

    print("""
1- Employee Name
2- Department
3- Job Title
4- Phone
5- Email
""")
    choice = input("Choose: ")

    if choice == "1":
        new_employee_name = input("New Employee Name: ")
        sql = "UPDATE employees SET employee_name=%s WHERE employee_id=%s"
        cursor.execute(sql, (new_employee_name, employee_id))

    elif choice == "2":
        new_department = input("New Department: ")
        sql = "UPDATE employees SET department=%s WHERE employee_id=%s"
        cursor.execute(sql, (new_department, employee_id))

    elif choice == "3":
        new_job_title = input("New Job Title: ")
        sql = "UPDATE employees SET job_title=%s WHERE employee_id=%s"
        cursor.execute(sql, (new_job_title, employee_id))

    elif choice == "4":
        new_phone = input("New Phone: ")
        sql = "UPDATE employees SET phone=%s WHERE employee_id=%s"
        cursor.execute(sql, (new_phone, employee_id))

    elif choice == "5":
        new_email = input("New Email: ")
        sql = "UPDATE employees SET email=%s WHERE employee_id=%s"
        cursor.execute(sql, (new_email, employee_id))

    else:
        print("Invalid Choice")
        return

    db.commit()

    if cursor.rowcount > 0:
        print("Employee Updated Successfully!")
    else:
        print("Employee ID Not Found!")


# هالدالة تحذف موظف نهائياً من السيستم عن طريق الآيدي حقه
def delete_employee():
    employee_id = input("Enter Employee ID: ")
    sql = "DELETE FROM employees WHERE employee_id=%s"

    cursor.execute(sql, (employee_id,))
    db.commit()

    if cursor.rowcount > 0:
        print("Employee Deleted Successfully!")
    else:
        print("Employee Not Found!")


# --- إدارة الأجهزة ---

# هالدالة عشان تضيف جهاز جديد وتربطه بالموظف  
def add_devices():
    serial_number = input("Serial Number:  ")
    employee_id = input("Employee ID: ")
    print("")

    device = input("1- Laptop\n2- Desktop\nDevice: ")
    brand = input("1- Dell\n2- HP\n3- Asus\n4- Apple\nBrand: ")
    model = input("Model: ")
    status = input("Status: ")
    department = input("Department: ")
    purchase_date  = input("Purchase Date: ")
    note     = input("Note: ")

    devices_type = {
        "1": "Laptop",
        "2": "Desktop"
    }

    device_status = {
        "1": "Available",
        "2": "Assigned",
        "3": "Maintenance",
        "4": "Retired"
    }

    device_brand = {
        "1": "Dell",
        "2": "HP",
        "3": "Asus",
        "4": "Apple"
    }

    device = devices_type.get(device)
    status = device_status.get(status)
    brand = device_brand.get(brand)

    sql = """
    INSERT INTO devices
    (serial_number, employee_id, device_type, brand, model, status, department, purchase_date, note)
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s) """

    values = (
        employee_id,
        device,
        brand, 
        model,
        serial_number,
        status,
        department,
        purchase_date,
        note
    )

    cursor.execute(sql, values)
    db.commit()


# هالدالة تعرض لك لستة بكل الأجهزة المسجلة عندك في النظام وبياناتها
def view_devices():
    cursor.execute("SELECT * FROM devices")
    devices = cursor.fetchall()

    for i in devices:
        print(f"====== SN {i[0]} ====== ")
        print(f"Employee ID  : {i[1]}")
        print(f"Device Type  : {i[2]}")
        print(f"Brand        : {i[3]}")
        print(f"Model        : {i[4]}")
        print(f"Status       : {i[5]}")
        print(f"Status       : {i[6]}")
        print(f"Department   : {i[7]}")
        print(f"Purchase Date: {i[8]}")
        print(f"Note         : {i[9]}")
        print(f"====================== ")


# هالدالة لتحديث وتعديل أي معلومة تخص جهاز معين باستخدام السيريال نمبر
def update_devices():
    serial_number = input("Enter Serial Number: ")

    print("""
1- Employee ID
2- Device Type
3- Brand
4- Model
5- Status
6- Department
7- Purchase Date
8- Note
""")
    choice = input("Choose: ")

    if choice == "1":
        new_employee_id = input("New Employee ID: ")
        sql = "UPDATE devices SET employee_id=%s WHERE serial_number=%s"
        cursor.execute(sql, (new_employee_id, serial_number))

    elif choice == "2":
        new_device = input("New Device Type: ")
        sql = "UPDATE devices SET device_type=%s WHERE serial_number=%s"
        cursor.execute(sql, (new_device, serial_number))

    elif choice == "3":
        new_brand = input("New Brand: ")
        sql = "UPDATE devices SET brand=%s WHERE serial_number=%s"
        cursor.execute(sql, (new_brand, serial_number))

    elif choice == "4":
        new_model = input("New Model: ")
        sql = "UPDATE devices SET model=%s WHERE serial_number=%s"
        cursor.execute(sql, (new_model, serial_number))

    elif choice == "5":
        new_status = input("New Status: ")
        sql = "UPDATE devices SET status=%s WHERE serial_number=%s"
        cursor.execute(sql, (new_status, serial_number))

    elif choice == "6":
        new_department = input("New Department: ")
        sql = "UPDATE devices SET department=%s WHERE serial_number=%s"
        cursor.execute(sql, (new_department, serial_number))

    elif choice == "7":
        new_purchase_date = input("New Purchase Date (YYYY-MM-DD): ")
        sql = "UPDATE devices SET purchase_date=%s WHERE serial_number=%s"
        cursor.execute(sql, (new_purchase_date, serial_number))

    elif choice == "8":
        new_note = input("New Note: ")
        sql = "UPDATE devices SET note=%s WHERE serial_number=%s"
        cursor.execute(sql, (new_note, serial_number))

    else:
        print("Invalid Choice")
        return

    db.commit()

    if cursor.rowcount > 0:
        print("Device Updated Successfully!")
    else:
        print("Device Not Found!")


# هالدالة تحذف جهاز كامل من قاعدة البيانات عن طريق السيريال نمبر
def delete_devices():
    serial_number = input("Enter Serial Number: ")
    sql = "DELETE FROM devices WHERE serial_number=%s"

    cursor.execute(sql, (serial_number,))
    db.commit()

    if cursor.rowcount > 0:
        print("Device Deleted Successfully!")
    else:
        print("Device Not Found!")


# --- القوائم والتحكم ---

# هذي قائمة خيارات الموظفين
def employee_menu():
    while True:
        print("""
========== Employee Management ==========

1- Add Employee
2- View Employees
3- Update Employee
4- Delete Employee
5- Back

=========================================
""")
        choice = input("Choose: ")

        if choice == "1":
            add_employee()
        elif choice == "2":
            view_employee()
        elif choice == "3":
            update_employee()
        elif choice == "4":
            delete_employee()
        elif choice == "5":
            break
        else:
            print("Invalid Choice!")


# هذي قائمة خيارات الأجهزة
def device_menu():
    while True:
        print("""
=========== Device Management ===========

1- Add Device
2- View Devices
3- Update Device
4- Delete Device
5- Back

=========================================
""")
        choice = input("Choose: ")

        if choice == "1":
            add_devices()
        elif choice == "2":
            view_devices()
        elif choice == "3":
            update_devices()
        elif choice == "4":
            delete_devices()
        elif choice == "5":
            break
        else:
            print("Invalid Choice!")


# هذا اللوب الأساسي اللي يشغل البرنامج ويعرض لك القائمة الرئيسية أول ما تفتح الملف
while True:
    print("""
========= IT Asset Management =========

1- Employee Management
2- Device Management
3- Exit

=======================================
""")
    choice = input("Choose: ")

    if choice == "1":
        employee_menu()
    elif choice == "2":
        device_menu()
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid Choice!")

