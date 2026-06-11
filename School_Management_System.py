import mysql.connector

# Connect to MySQL
try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",        
        password="",
        database="sms"
    )
    cursor = conn.cursor ()
    print("Database Connection Successful.")
except mysql.connector.Error as err:
    print ("Database Connection Error :", err)
    exit()


#----STUDENT-----
def valid_Student_ID():
    while True:
        try:
            Student_ID = int(input("Enter Student_ID: "))

            cursor.execute("SELECT STUDENT_ID FROM STUDENTS WHERE STUDENT_ID=%s",(Student_ID,))
            if cursor.fetchone():
                return Student_ID
            else:
                print("Student_ID does not exist.")
                return None

        except ValueError:
            print("Student_ID must be an integer.")
            return None
            
def add_student(NAME, GENDER, DOB, CLASS_NAME, SECTION, FATHER_NAME, MOTHER_NAME, GUARDIAN_NAME, ADDRESS, PHONE):       
    query = "INSERT INTO STUDENTS (NAME, GENDER, DOB, CLASS_NAME, SECTION, FATHER_NAME, MOTHER_NAME, GUARDIAN_NAME, ADDRESS, PHONE) VALUES(%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"
    values = (NAME, GENDER, DOB, CLASS_NAME, SECTION, FATHER_NAME, MOTHER_NAME, GUARDIAN_NAME, ADDRESS, PHONE)
    try:
        cursor.execute(query,values)
        conn.commit()
        print("Student Added Successfully.")
    except mysql.connector.Error as err:
        print("Error:", err)

def view_student():
    try:
        cursor.execute("SELECT * FROM STUDENTS")
        print("\n--Student Information--")
        for (STUDENT_ID, NAME, GENDER, DOB, CLASS_NAME, SECTION, FATHER_NAME, MOTHER_NAME, GUARDIAN_NAME, ADDRESS, PHONE) in cursor.fetchall():
            print(f"\nSTUDENT_ID: {STUDENT_ID}, NAME: {NAME}, GENDER: {GENDER}, DOB: {DOB}, CLASS_NAME: {CLASS_NAME}, SECTION: {SECTION}, FATHER_NAME: {FATHER_NAME}, MOTHER_NAME: {MOTHER_NAME}, GUARDIAN_NAME: {GUARDIAN_NAME}, ADDRESS: {ADDRESS}, PHONE: {PHONE}")
    except mysql.connector.Error as err:
        print("Error:", err)

def update_student(STUDENT_ID, NAME, GENDER, DOB, CLASS_NAME, SECTION, FATHER_NAME, MOTHER_NAME, GUARDIAN_NAME, ADDRESS, PHONE):
    query = "UPDATE STUDENTS SET NAME= %s, GENDER= %s, DOB= %s, CLASS_NAME= %s, SECTION= %s, FATHER_NAME= %s, MOTHER_NAME= %s, GUARDIAN_NAME= %s, ADDRESS= %s, PHONE= %s WHERE STUDENT_ID= %s"
    values = (NAME, GENDER, DOB, CLASS_NAME, SECTION, FATHER_NAME, MOTHER_NAME, GUARDIAN_NAME, ADDRESS, PHONE, STUDENT_ID)
    try:
        cursor.execute(query,values)
        conn.commit()
        print("Student Data Updated Successfully.")
    except mysql.connector.Error as err:
        print("Error:", err)

def delete_student(STUDENT_ID):
    query = "DELETE FROM STUDENTS WHERE STUDENT_ID=%s"
    try:
        cursor.execute(query,(STUDENT_ID,))
        conn.commit()
        print("Student Record Deleted Successfully.")
    except mysql.connector.Error as err:
        print("Error:", err)
    
def student_menu():
    while True:
        print("\n---STUDENT MANAGEMENT---")
        print("1. Add New Student")
        print("2. View Student Table")
        print("3. Update Student Table")
        print("4. Delete Student")
        print("5. Main Menu")

        choice = input("Enter Choice:")
        
        if choice == '1':
            n = input("Name: ")
            g = input("Gender: ")
            dob = input("DOB (YYYY-MM-DD): ")
            cn = input("Class: ")
            sec = input("Section: ")
            fn = input("Father's Name: ")
            mn = input("Mother's Name: ")
            gn = input("Guardian Name: ")
            ad = input("Address: ")
            ph = input("Phone Number (10 digit start with 6/7/8/9): ")
            add_student(n,g,dob,cn,sec,fn,mn,gn,ad,ph)

        elif choice == '2':
            view_student()

        elif choice == '3':
            sid = valid_Student_ID()
            if sid is None:
                continue
            n = input("New Name: ")
            g = input("New Gender: ")
            dob = input("New DOB (YYYY-MM-DD): ")
            cn = input("New Class: ")
            sec = input("New Section: ")
            fn = input("New Father's Name: ")
            mn = input("New Mother's Name: ")
            gn = input("New Guardian Name: ")
            ad = input("New Address: ")
            ph = input("New Phone Number (10 digit start with 6/7/8/9): ")
            update_student(sid,n,g,dob,cn,sec,fn,mn,gn,ad,ph)

        elif choice == '4':
            sid = valid_Student_ID()
            if sid is None:
                continue
            delete_student(sid)

        elif choice == '5':
            break

        else:
            print("Invalid choice. Try again.")

#-----REPORT------
def valid_Report_ID():
    while True:
        try:
            Report_ID = int(input("Enter Report_ID: "))

            cursor.execute("SELECT REPORT_ID FROM REPORTS WHERE REPORT_ID=%s",(Report_ID,))
            if cursor.fetchone():
                return Report_ID
            else:
                print("Report_ID does not exist.")
                return None

        except ValueError:
            print("Report_ID must be an integer.")
            return None


def add_report(STUDENT_ID, EXAM_NAME, TOTAL_MARKS, MARKS_OBTAINED, PERCENTAGE, GRADE):
    query = "INSERT INTO REPORTS (STUDENT_ID, EXAM_NAME, TOTAL_MARKS, MARKS_OBTAINED, PERCENTAGE, GRADE) VALUES(%s, %s, %s, %s, %s, %s)"
    values = (STUDENT_ID, EXAM_NAME, TOTAL_MARKS, MARKS_OBTAINED, PERCENTAGE, GRADE)
    try:
        cursor.execute(query,values)
        conn.commit()
        print("Report Added Successfully.")
    except mysql.connector.Error as err:
        print("Error:", err)
    
def view_report():
    try:
        cursor.execute("SELECT * FROM REPORTS")
        print("\n--Student Report--")
        for (REPORT_ID, STUDENT_ID, EXAM_NAME, TOTAL_MARKS, MARKS_OBTAINED, PERCENTAGE, GRADE) in cursor.fetchall():
            print(f"\nREPORT_ID: {REPORT_ID}, STUDENT_ID: {STUDENT_ID}, EXAM_NAME: {EXAM_NAME}, TOTAL_MARKS: {TOTAL_MARKS}, MARKS_OBTAINED: {MARKS_OBTAINED}, PERCENTAGE: {PERCENTAGE}, GRADE: {GRADE}")
        
    except mysql.connector.Error as err:
        print("Error:", err)
    
def update_report(REPORT_ID, STUDENT_ID, EXAM_NAME, TOTAL_MARKS, MARKS_OBTAINED, PERCENTAGE, GRADE):
    query = "UPDATE REPORTS SET STUDENT_ID= %s, EXAM_NAME= %s, TOTAL_MARKS= %s, MARKS_OBTAINED= %s, PERCENTAGE= %s, GRADE= %s WHERE REPORT_ID= %s"
    values = (STUDENT_ID, EXAM_NAME, TOTAL_MARKS, MARKS_OBTAINED, PERCENTAGE, GRADE, REPORT_ID)
    try:
        cursor.execute(query,values)
        conn.commit()
        print("Report Updated Successfully.")
    except mysql.connector.Error as err:
        print("Error:", err)
    
def report_menu():
    while True:
        print("\n---REPORT MANAGEMENT---")
        print("1. Add Report")
        print("2. View Report Table")
        print("3. Update Report")
        print("4. Main Menu")

        choice = input("Enter Choice:")
        
        if choice == '1':
            sid = valid_Student_ID()
            if sid is None:
                continue
            exam = input("Enter Exam_Name:")
            total = int(input("Enter Total_Marks:"))
            if total <= 0:
                print("Total Marks must be greater than 0.")
                continue
            obtained = int(input("Enter Obtained_Marks:"))
            if obtained < 0 or obtained > total:
                print("Invalid Marks.")
                continue
            p = (obtained/total)*100
            if p>=90:
                g = "A+"
            elif p>=80:
                g = "A"
            elif p>=70:
                g = "B+"
            elif p>=65:
                g = "B"
            elif p>=60:
                g = "C"
            else:
                g= "D"
            add_report(sid,exam,total,obtained,p,g)

        elif choice == '2':
            view_report()
            
        elif choice == '3':
            rid = valid_Report_ID()
            if rid is None:
                continue
            sid = valid_Student_ID()
            if sid is None:
                continue
            exam = input("New Exam_Name:")
            total = int(input("New Total_Marks:"))
            if total <= 0:
                print("Total Marks must be greater than 0.")
                continue
            obtained = int(input("New Obtained_Marks:"))
            if obtained < 0 or obtained > total:
                print("Invalid Marks.")
                continue
            p = (obtained/total)*100
            if p>=90:
                g = "A+"
            elif p>=80:
                g = "A"
            elif p>=70:
                g = "B+"
            elif p>=65:
                g = "B"
            elif p>=60:
                g = "C"
            else:
                g= "D"
            update_report(rid,sid,exam,total,obtained,p,g)
            
        elif choice == '4':
            break

        else:
            print("Invalid choice. Try again.")

#-----FEES-----
def valid_Fee_ID():
    while True:
        try:
            Fee_ID = int(input("Enter Fee_ID: "))

            cursor.execute("SELECT FEE_ID FROM FEES WHERE FEE_ID=%s",(Fee_ID,))
            if cursor.fetchone():
                return Fee_ID
            else:
                print("Fee_ID does not exist.")
                return None

        except ValueError:
            print("Fee_ID must be an integer.")
            return None


def add_fees(STUDENT_ID, TOTAL_FEE, PAID_FEE):
    query = "INSERT INTO FEES (STUDENT_ID, TOTAL_FEE, PAID_FEE) VALUES(%s, %s, %s)"
    values = (STUDENT_ID, TOTAL_FEE, PAID_FEE)
    try:
        cursor.execute(query,values)
        conn.commit()
        print("New Fees Added Successfully.")
    except mysql.connector.Error as err:
        print("Error:", err)

def view_fees():
    try:
        cursor.execute("SELECT * FROM FEES")
        print("\n--Fees Table--")
        for (FEE_ID, STUDENT_ID, TOTAL_FEE, PAID_FEE) in cursor.fetchall():
            print(f"\nFEE_ID: {FEE_ID}, STUDENT_ID: {STUDENT_ID}, TOTAL_FEE: {TOTAL_FEE}, PAID_FEE: {PAID_FEE}")
        
    except mysql.connector.Error as err:
        print("Error:", err)

def update_fees(FEE_ID, STUDENT_ID, TOTAL_FEE, PAID_FEE):
    query = "UPDATE FEES SET STUDENT_ID= %s, TOTAL_FEE= %s, PAID_FEE= %s WHERE FEE_ID= %s"
    values = (STUDENT_ID, TOTAL_FEE, PAID_FEE, FEE_ID)
    try:
        cursor.execute(query,values)
        conn.commit()
        print("Fees Updated Successfully.")
    except mysql.connector.Error as err:
        print("Error:", err)

def fees_menu():
    while True:
        print("\n---FEE MANAGEMENT---")
        print("1. Add Fees")
        print("2. View Fees Table")
        print("3. Update Fees")
        print("4. Main Menu")

        choice = input("Enter Choice:")
        
        if choice == '1':
            STUDENT_ID = valid_Student_ID()
            if STUDENT_ID is None:
                continue
            TOTAL_FEE = float(input("Enter Total_Fee:"))
            PAID_FEE = float(input("Enter Paid_Fee:"))
            if PAID_FEE > TOTAL_FEE:
                print("Paid Fee cannot exceed Total Fee.")
                continue
            add_fees(STUDENT_ID, TOTAL_FEE, PAID_FEE)

        elif choice == '2':
            view_fees()

        elif choice == '3':
            FEE_ID = valid_Fee_ID()
            if FEE_ID is None:
                continue
            STUDENT_ID = valid_Student_ID()
            if STUDENT_ID is None:
                continue
            TOTAL_FEE = float(input("New Total_Fee:"))
            PAID_FEE = float(input("New Paid_Fee:"))
            if PAID_FEE > TOTAL_FEE:
                print("Paid Fee cannot exceed Total Fee.")
                continue
            update_fees(FEE_ID, STUDENT_ID, TOTAL_FEE, PAID_FEE)
            
        elif choice == '4':
            break

        else:
            print("Invalid choice. Try again.")
            
#-----STAFF-------
def valid_Staff_ID():
    while True:
        try:
            Staff_ID = int(input("Enter Staff_ID: "))

            cursor.execute("SELECT STAFF_ID FROM STAFF WHERE STAFF_ID=%s",(Staff_ID,))
            if cursor.fetchone():
                return Staff_ID
            else:
                print("Staff_ID does not exist.")
                return None

        except ValueError:
            print("Staff_ID must be an integer.")
            return None


def add_staff(NAME, GENDER, DOB, ROLE, DEPARTMENT, QUALIFICATION, JOIN_DATE, SALARY, ADDRESS, PHONE):
    query = "INSERT INTO STAFF (NAME, GENDER, DOB, ROLE, DEPARTMENT, QUALIFICATION, JOIN_DATE, SALARY, ADDRESS, PHONE) VALUES(%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"
    values = (NAME, GENDER, DOB, ROLE, DEPARTMENT, QUALIFICATION, JOIN_DATE, SALARY, ADDRESS, PHONE)
    try:
        cursor.execute(query,values)
        conn.commit()
        print("Staff Added Successfully.")
    except mysql.connector.Error as err:
        print("Error:", err)

def view_staff():
    try:
        cursor.execute("SELECT * FROM STAFF")
        print("\n--Staff Information--")
        for (STAFF_ID, NAME, GENDER, DOB, ROLE, DEPARTMENT, QUALIFICATION, JOIN_DATE, SALARY, ADDRESS, PHONE) in cursor.fetchall():
            print(f"\nSTAFF_ID: {STAFF_ID}, NAME: {NAME}, GENDER: {GENDER}, DOB: {DOB}, ROLE: {ROLE}, DEPARTMENT: {DEPARTMENT}, QUALIFICATION: {QUALIFICATION}, JOIN_DATE: {JOIN_DATE}, SALARY: {SALARY}, ADDRESS: {ADDRESS}, PHONE: {PHONE}")
        
    except mysql.connector.Error as err:
        print("Error:", err)
        
def update_staff(STAFF_ID, NAME, GENDER, DOB, ROLE, DEPARTMENT, QUALIFICATION, JOIN_DATE, SALARY, ADDRESS, PHONE):
    query = "UPDATE STAFF SET NAME= %s, GENDER= %s, DOB= %s, ROLE= %s, DEPARTMENT= %s, QUALIFICATION= %s, JOIN_DATE= %s, SALARY= %s, ADDRESS= %s, PHONE= %s WHERE STAFF_ID= %s"
    values = (NAME, GENDER, DOB, ROLE, DEPARTMENT, QUALIFICATION, JOIN_DATE, SALARY, ADDRESS, PHONE, STAFF_ID)
    try:
        cursor.execute(query,values)
        conn.commit()
        print("Staff Updated Successfully.")
    except mysql.connector.Error as err:
        print("Error:", err)
    
def delete_staff(STAFF_ID):
    query = "DELETE FROM STAFF WHERE STAFF_ID=%s"
    try:
        cursor.execute(query,(STAFF_ID,))
        conn.commit()
        print("Staff Record Deleted Successfully.")
    except mysql.connector.Error as err:
        print("Error:", err)

def staff_menu():
    while True:
        print("\n---STAFF MANAGEMENT---")
        print("1. Add New Staff")
        print("2. View Staff Table")
        print("3. Update Staff Table")
        print("4. Delete Staff")
        print("5. Main Menu")

        choice = input("Enter Choice:")

        if choice == '1':
            NAME = input("Name:")
            GENDER = input("Gender:")
            DOB = input("DOB (YYYY-MM-DD):")
            ROLE = input("Role:")
            DEPARTMENT = input("Department:")
            QUALIFICATION = input("Qualification:")
            JOIN_DATE = input("Joining Date (YYYY-MM-DD):")
            SALARY = float(input("Salary:"))
            ADDRESS = input("Address:")
            PHONE = input("Phone No. (10 digit start with 6/7/8/9):")
            add_staff(NAME, GENDER, DOB, ROLE, DEPARTMENT, QUALIFICATION, JOIN_DATE, SALARY, ADDRESS, PHONE)

        elif choice == '2':
            view_staff()

        elif choice == '3':
            STAFF_ID = valid_Staff_ID()
            if STAFF_ID is None:
                continue
            NAME = input("New Name:")
            GENDER = input("New Gender:")
            DOB = input("New DOB (YYYY-MM-DD):")
            ROLE = input("New Role:")
            DEPARTMENT = input("New Department:")
            QUALIFICATION = input("New Qualification:")
            JOIN_DATE = input("New Joining Date (YYYY-MM-DD):")
            SALARY = float(input("New Salary:"))
            ADDRESS = input("New Address:")
            PHONE = input("New Phone No.(10 digit start with 6/7/8/9):")
            update_staff(STAFF_ID, NAME, GENDER, DOB, ROLE, DEPARTMENT, QUALIFICATION, JOIN_DATE, SALARY, ADDRESS, PHONE)

        elif choice == '4':
            STAFF_ID = valid_Staff_ID()
            if STAFF_ID is None:
                continue
            delete_staff(STAFF_ID)
            
        elif choice == '5':
            break

        else:
            print("Invalid choice. Try again.")


#-----ATTENDANCE-------

   #-----Student Attendance------
def valid_Student_Attendance_ID():
    while True:
        try:
            Student_Attendance_ID = int(input("Enter Student_Attendance_ID: "))

            cursor.execute("SELECT ATTENDANCE_ID FROM STUDENT_ATTENDANCE WHERE ATTENDANCE_ID=%s",(Student_Attendance_ID,))
            if cursor.fetchone():
                return Student_Attendance_ID
            else:
                print("Student_Attendance_ID does not exist.")
                return None

        except ValueError:
            print("Student_Attendance_ID must be an integer.")
            return None


def add_student_attendance(STUDENT_ID, ATTENDANCE_DATE, STATUS):
    query = "INSERT INTO STUDENT_ATTENDANCE (STUDENT_ID, ATTENDANCE_DATE, STATUS) VALUES(%s, %s, %s)"
    values = (STUDENT_ID, ATTENDANCE_DATE, STATUS)
    try:
        cursor.execute(query,values)
        conn.commit()
        print("Attendance Recorded")
    except mysql.connector.Error as err:
        print("Error:", err)

def view_student_attendance():
    try:
        cursor.execute("SELECT * FROM STUDENT_ATTENDANCE")
        print("\n--Student Attendance Information--")
        for (ATTENDANCE_ID, STUDENT_ID, ATTENDANCE_DATE, STATUS) in cursor.fetchall():
            print(f"\nATTENDANCE_ID: {ATTENDANCE_ID}, STUDENT_ID: {STUDENT_ID}, ATTENDANCE_DATE: {ATTENDANCE_DATE}, STATUS: {STATUS}")
    except mysql.connector.Error as err:
        print("Error:", err)

def update_student_attendance(ATTENDANCE_ID, STUDENT_ID, ATTENDANCE_DATE, STATUS):
    query = "UPDATE STUDENT_ATTENDANCE SET STUDENT_ID= %s, ATTENDANCE_DATE= %s, STATUS= %s WHERE ATTENDANCE_ID= %s"
    values = (STUDENT_ID, ATTENDANCE_DATE, STATUS, ATTENDANCE_ID)
    try:
        cursor.execute(query,values)
        conn.commit()
        print("Attendance Updated Successfully.")
    except mysql.connector.Error as err:
        print("Error:", err)


        
def student_attendance_menu():
    while True:
        print("\n---STUDENT ATTENDANCE MANAGEMENT---")
        print("1. Mark Attendance")
        print("2. View Attendance")
        print("3. Update Attendance")
        print("4. Back")

        choice = input("Enter Choice:")

        if choice == '1':
            STUDENT_ID = valid_Student_ID()
            if STUDENT_ID is None:
                continue
            ATTENDANCE_DATE = input("Attendance Date (YYYY-MM-DD):") 
            STATUS = input("Status (Present/Absent): ").strip().lower()
            if STATUS not in ["present", "absent"]:
                print("Invalid Status.")
                continue
            STATUS = STATUS.capitalize()
            add_student_attendance(STUDENT_ID, ATTENDANCE_DATE, STATUS)

        elif choice == '2':
            view_student_attendance()

        elif choice == '3':
            ATTENDANCE_ID = valid_Student_Attendance_ID()
            if ATTENDANCE_ID is None:
                continue
            STUDENT_ID = valid_Student_ID()
            if STUDENT_ID is None:
                continue
            ATTENDANCE_DATE = input("New Attendance Date (YYYY-MM-DD):") 
            STATUS = input("Status (Present/Absent): ").strip().lower()
            if STATUS not in ["present", "absent"]:
                print("Invalid Status.")
                continue
            STATUS = STATUS.capitalize()
            update_student_attendance(ATTENDANCE_ID, STUDENT_ID, ATTENDANCE_DATE, STATUS)

        elif choice == '4':
            break

        else:
            print("Invalid choice. Try again.")

    
   #-----Staff Attendance------
def valid_Staff_Attendance_ID():
    while True:
        try:
            Staff_Attendance_ID = int(input("Enter Staff_Attendance_ID: "))

            cursor.execute("SELECT ATTENDANCE_ID FROM STAFF_ATTENDANCE WHERE ATTENDANCE_ID=%s",(Staff_Attendance_ID,))
            if cursor.fetchone():
                return Staff_Attendance_ID
            else:
                print("Staff_Attendance_ID does not exist.")
                return None

        except ValueError:
            print("Staff_Attendance_ID must be an integer.")
            return None

            
def add_staff_attendance(STAFF_ID, ATTENDANCE_DATE, STATUS):
    query = "INSERT INTO STAFF_ATTENDANCE (STAFF_ID, ATTENDANCE_DATE, STATUS) VALUES(%s, %s, %s)"
    values = (STAFF_ID, ATTENDANCE_DATE, STATUS)
    try:
        cursor.execute(query,values)
        conn.commit()
        print("Attendance Recorded")
    except mysql.connector.Error as err:
        print("Error:", err)

def view_staff_attendance():
    try:
        cursor.execute("SELECT * FROM STAFF_ATTENDANCE")
        print("\n--Staff Attendance Information--")
        for (ATTENDANCE_ID, STAFF_ID, ATTENDANCE_DATE, STATUS) in cursor.fetchall():
            print(f"\nATTENDANCE_ID: {ATTENDANCE_ID}, STAFF_ID: {STAFF_ID}, ATTENDANCE_DATE: {ATTENDANCE_DATE}, STATUS: {STATUS}")
    except mysql.connector.Error as err:
        print("Error:", err)

def update_staff_attendance(ATTENDANCE_ID, STAFF_ID, ATTENDANCE_DATE, STATUS):
    query = "UPDATE STAFF_ATTENDANCE SET STAFF_ID= %s, ATTENDANCE_DATE= %s, STATUS= %s WHERE ATTENDANCE_ID= %s"
    values = (STAFF_ID, ATTENDANCE_DATE, STATUS, ATTENDANCE_ID)
    try:
        cursor.execute(query,values)
        conn.commit()
        print("Attendance Updated Successfully.")
    except mysql.connector.Error as err:
        print("Error:", err)


        
def staff_attendance_menu():
    while True:
        print("\n---STAFF ATTENDANCE MANAGEMENT---")
        print("1. Mark Attendance")
        print("2. View Attendance")
        print("3. Update Attendance")
        print("4. Back")

        choice = input("Enter Choice:")

        if choice == '1':
            STAFF_ID = valid_Staff_ID()
            if STAFF_ID is None:
                continue
            ATTENDANCE_DATE = input("Attendance Date (YYYY-MM-DD):") 
            STATUS = input("Status (Present/Absent): ").strip().lower()
            if STATUS not in ["present", "absent"]:
                print("Invalid Status.")
                continue
            STATUS = STATUS.capitalize()
            add_staff_attendance(STAFF_ID, ATTENDANCE_DATE, STATUS)

        elif choice == '2':
            view_staff_attendance()

        elif choice == '3':
            ATTENDANCE_ID = valid_Staff_Attendance_ID()
            if ATTENDANCE_ID is None:
                continue
            STAFF_ID = valid_Staff_ID()
            if STAFF_ID is None:
                continue
            ATTENDANCE_DATE = input("New Attendance Date (YYYY-MM-DD):") 
            STATUS = input("Status (Present/Absent): ").strip().lower()
            if STATUS not in ["present", "absent"]:
                print("Invalid Status.")
                continue
            STATUS = STATUS.capitalize()
            update_staff_attendance(ATTENDANCE_ID, STAFF_ID, ATTENDANCE_DATE, STATUS)

        elif choice == '4':
            break

        else:
            print("Invalid choice. Try again.")

            

def attendance_menu():
    while True:
        print("\n---ATTENDANCE MANAGEMENT---")
        print("1. Student Attendance Management")
        print("2. Staff Attendance Management")
        print("3. Main Menu")

        choice = input("Enter Choice:")

        if choice == '1':
            student_attendance_menu()

        elif choice == '2':
            staff_attendance_menu()

        elif choice == '3':
            break

        else:
            print("Invalid choice. Try again.")


#------Main--------
def main():
    while True:
        print("\n---SCHOOL MANAGEMENT SYSTEM---")
        print("1. Student Management")
        print("2. Staff Management")
        print("3. Fee Management")
        print("4. Attendance Management")
        print("5. Report Card Management")
        print("6. Exit")

        choice = input("Enter Choice:")

        if choice == '1':
            student_menu()

        elif choice == '2':
            staff_menu()

        elif choice == '3':
            fees_menu()

        elif choice == '4':
            attendance_menu()

        elif choice == '5':
            report_menu()

        elif choice == '6':
            break

        else:
           print("Invalid choice. Try again.")
           
    cursor.close()
    conn.close()

if __name__ == "__main__":
    main()

    

        

        
    
