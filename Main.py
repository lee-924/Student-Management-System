from tabulate import tabulate
from datetime import datetime
import mysql.connector

#STUDENT DATA MANAGEMENT PROGRAM

# Connecting to database
mydb = mysql.connector.connect(
    host="localhost",      
    user="root",           
    password="Abdul1348", 
    database="lee"      # Database Name
)
cursor = mydb.cursor()


# ||  MAIN MENU
def MainPage() :
    print("\n \n------- STUDENT MANAGEMENT SYSTEM -------\n")

    print("General Instructions:" \
    "\nEnter ONLY A NUMBER as per your choice throughout the program,\nHowever you may enter data when it is mentioned or needed.\n \n ")
    print("Select any one mode from below: ")
    print("1 --> TEACHER\n" \
    "2 --> STUDENT\n" \
    "3 --> Exit Program")
    mode = int(input("Choose an option: "))
    if mode==1: 
        print("\n---- Selected Admin mode ----")
        print('Type 0000 to go back. ')
        password = int(input("Enter password for Teacher: "))
        if password == 1234:
            print("||| ACCESS GRANTED |||")
            TeacherMode()
        elif password == 0000: 
            MainPage()
        else : 
            print("Wrong password. Try again;")
            MainPage()
    elif mode== 2: 
        print("\n---- Selected Student Mode ----")
        roll = int(input("Enter Admission Number of student: "))
        StudentModeID(roll)
    elif mode == 3:
        cursor.close()
        mydb.close() 
        print('Program Ended.')

    else : 
        print("Wrong choice, try again")
        MainPage()

# TEACHER MODE 
def TeacherMode() : 
    
        print('\n\n--- TEACHER MAIN MENU ---\n')
        print('Choose any of the following:')
        print('1 --> Student Data Section\n' \
        '2 --> Finance Section\n' \
        '3 --> Marks/Grading Section\n' \
        '4 --> Analysis Section\n' \
        '5 --> View Suggestions\n'\
        '6 --> Exit')
        n = int(input("\nEnter the section you want to visit (1-6) : "))
        if n==1:
            StudentDataMenu()
        elif n==2: 
            FinanceSectMenu()
        elif n==3: 
            GradingSectMenu()
        elif n==4: 
            analysisSect()
        elif n==5: 
            viewSuggestions()
        elif n==6: 
            MainPage()
        else: 
            print('\n--- INVALID INPUT, PLEASE TRY AGAIN. ---\n')
            TeacherMode()





def getStudentData() : 
    cursor.execute("SELECT * FROM AllStudentInfo")

    # Get result
    result = cursor.fetchall()

    students = []
    for row in result:
        students.append(list(row))
    
    return students







header = ["Adm No",'Roll','Name','Class','Date of Admission']

   

# T1 || STUDENT DATA SECTION 

def StudentDataMenu() :
    print('\n--- STUDENT DATA MENU ---\n')
    print("Choose an option from the following:\n"\
        "1 --> See all Student data\n" \
        "2 --> See Specific Student data\n" \
        "3 --> Add Student Data\n" \
        "4 --> Delete Student Data\n" \
        "5 --> Exit to Main Menu\n")
    perm = int(input("Enter the section you want to visit (1-5) : "))

# T1 - 1.1 || All Student Data 
    if perm==1: 
        print("--- ALL STUDENT DATA ---\n")
        students = getStudentData()
        print(tabulate(students,header, tablefmt="grid"))
        ExitMenu(1,2,'previous menu',StudentDataMenu)
        
    elif perm==2 :
        SpecificStudent()
    elif perm==3:
        print('Are you sure you want to add a new student?\n ')
        print('1 --> Add a new student\n' \
        '2 --> Cancel and Exit to previous menu\n')

        n = int(input('Choose an option: '))
        if n==1: 
            AddStudent()
        elif n==2:
            StudentDataMenu()
        else: 
            print('\nWRONG INPUT\n')
            StudentDataMenu()
    elif perm==4: 
        print('Are you sure you want to delete a student data?\n ')
        print('1 --> yes I am sure.\n' \
        '2 --> Cancel and Exit to previous menu\n')

        n = int(input('Choose an option: '))
        if n==1: 
            DeleteStudent()
        elif n==2:
            StudentDataMenu()
        else: 
            print('\nWRONG INPUT\n')
            StudentDataMenu()
    elif perm==5:
        TeacherMode()
    else: 
        print('WRONG INPUT')
        StudentDataMenu()

# T1 - 1.2 || SPECIFIC STUDENT DATA
def SpecificStudent() :  
    print('\nType 0000 to return to previous menu')
    n = int(input('Enter Student Admission Number:'))
    if n==0000:
        StudentDataMenu()
    else: 
        students = getStudentData()

        for i in range(len(students)):
            no = students[i]
            if no[0]== n: 
                pop = [students[i]] 
                print(tabulate(pop,header, tablefmt="grid"))
                ExitMenu(1,2,'Another Student Detail',SpecificStudent)
                break
            elif i+1 == len(students): 
                print("\nAdm no: ",n,' was NOT found.\n')
                ExitMenu(1,2,'Try again',SpecificStudent)
                break
            elif no[1] != n:
                continue

    
 # T1 - 1.3 || ADD NEW STUDENT
def AddStudent() :
    print('--- ADD STUDENT MODE ---')
    cursor.execute('Select AdmNo from allstudentinfo')
    list = cursor.fetchall()
    li = []
    for i in list : 
        li.append(int(i))
    print('All the current AdmNo stored are: ')
    print(li)

    AdmNo = int(input('Enter Admission Number: '))

# checking if Adm No pre-exists: 
    cursor.execute('Select * from allstudentinfo where AdmNo='+str(AdmNo))
    verify = cursor.fetchall()
    if verify==[]: 

        Name = input('Enter Name of the Student: ')
        Roll = int(input('Enter roll of student: '))
        Class = int(input('Enter Class: '))
        DateOfAdm = input('Enter Date of Admission (YYYY/MM/DD): ')

        print('Details provided are as follows: ')
        li = [[AdmNo,Roll,Name,Class,DateOfAdm]]
        print(li)
        print(tabulate(li,header, tablefmt='grid'))
        print("Please confirm if the details are correct: ")
        print('1 --> Confirmed\n2 --> Try Again\n3 --> Cancel')
        n = int(input('\nChoose an option: '))
        if n==1:
            pp = (AdmNo, Roll, Name, Class, DateOfAdm)
            sql = "INSERT INTO AllStudentInfo VALUES (%s, %s, %s, %s, %s)"
            cursor.execute(sql, pp)
            mydb.commit()


            print('Student data added succesfully!!')
            print('\n would you like to add addtional data of the student: ')
            print('1 --> Add financial data\n' \
            '2 --> Add Grades data\n' \
            '3 --> Exit to main menu')
            choice = int(input('Enter a choice (1-3): '))
            if choice==1: 
                AddFinance(AdmNo,Name)
                print('1 --> Add Grades data')
                print('2 --> Exit to main menu')
                choice = int(input('Enter a choice: '))
                if choice==1: 
                    AddGrade(AdmNo)
                    print('All data added successfully')
                    TeacherMode()
                elif choice==2: 
                    TeacherMode()
                else: 
                    print('Wrong input --> Try to add the details separately.')
                    TeacherMode()

            elif choice==2: 
                AddGrade(AdmNo)
                print('1 --> Add financial data\n' \
                '2 --> Exit to main menu')
                choice = int(input('Enter a choice: '))
                if choice==1: 
                    AddFinance(AdmNo,Name)
                    print('All data added successfully')
                    TeacherMode()
                elif choice==2: 
                    TeacherMode()
                else: 
                    print('Wrong input --> Try to add the details separately.')
                    TeacherMode()
            else: 
                print('Wrong input --> Try to add the details separately.')
                TeacherMode()
                

        elif n==2: 
            print('You may try again \n')
            AddStudent()
        elif n==3: 
            print('Returning to previous menu...')
            StudentDataMenu()
        else: 
            print('WRONG INPUT ...bro had one job 🥀')
            StudentDataMenu()
    else: 
        print('AdmNo already exists!!!')
        print(tabulate(verify,header,tablefmt='grid'))
        ExitMenu(1,2,'ADD NEW STUDENT',AddStudent)

    

    


 
 # T1| 1.4 |||DELETE STUDENT ||| 
def DeleteStudent() :
    print('\n--- DELETE STUDENT MODE ---\n')
    print('you must know the Admission Number of the student that needs to be deleted.')
    print("Choose one of the following: ")
    print('1 --> Display All Student Data\n' \
    '2 --> Delete Student data directly\n' \
    '3 --> Return to Student Data Menu' \
    '4 --> Exit to Main Menu')
    n = int(input("Choose an option: "))
    if n==1: 
        students = getStudentData()
        print(tabulate(students,header,tablefmt='grid'))
        print('1 --> Delete Student data\n' \
        '2 --> Return to previous menu')
        n2 = int(input("Choose an option: "))
        if n2==1: 
            delAdmNo = str(input('Enter Admission number of the student: '))
            dispex = 'Select * from AllStudentInfo where Admno='+delAdmNo+';'
            cursor.execute(dispex)
            out = cursor.fetchall()
            print("THE STUDENT DATA THAT GOT DELETED: ")
            print(tabulate(list(out),header,tablefmt='grid'))
            
            delex = 'delete from AllStudentInfo WHERE AdmNo='+delAdmNo+';'
            cursor.execute(delex)
            mydb.commit()
            print("\nStudent data deleted.\n")
            print('\nUPDATED TABLE: ')
            students = getStudentData()
            print(tabulate(students,header,tablefmt='grid'))

            ExitMenu(1,2,'Delete student menu',DeleteStudent) 
        elif n2==2:
            DeleteStudent()

    elif n==2: 
        delAdmNo = str(input('Enter Admission number of the student: '))
        delex = 'delete from AllStudentInfo WHERE AdmNo='+delAdmNo+';'
        cursor.execute(delex)
        mydb.commit()
        print("Student data deleted.")
        cursor.execute('select * from AllStudentInfo')
        out = cursor.fetchall()
        print(out) 
    elif n==3:
        StudentDataMenu()
    elif n==4:
        TeacherMode()
       

            
    
def ExitMenu(n,n2,backMenu,f1) :
    print('',n,' --> Return to ', backMenu,"\n",
          n2, ' --> Exit to Main Menu')
    inp= int(input('\nChoose an option: '))
    if inp==n: 
        f1()
    elif inp==n2:
        TeacherMode()
    else: 
        ExitMenu(n,n2,backMenu,f1)

#T2 || FINANCE SECTION 

# COMMON CODE FOR T2 
Financeheader = ['Admin No','Name','Class','Paid upto: ','Tuition Fees Left','No of times payed']
def fees(Class) :
    if Class<5:
        Fees = 300
    elif 5<Class<9:
        Fees = 500
    elif 9<Class<13:
        Fees = 1000

    return Fees
# FINANCE MAIN MENU
def FinanceSectMenu() :
    print('\n\n --- FINANCE SECTION --- \n\n')
    print('Choose any of the following: ')
    print('1 --> All Student Finance Data\n' \
    '2 --> Specific Student Finance Data\n' \
    '3 --> Add New Finance Data\n' \
    '4 --> Update Finance Data\n' \
    '5 --> Exit to Main menu\n')

    n = int(input("Choose an option (1-5): "))
    if n==1: 
        AllStudentFinanceData()
        ExitMenu(1,2,'Finance Section Menu',FinanceSectMenu)
    if n==2: 
        print('Type 0000 to cancel')
        AdmNo = int(input('Enter the Admission number of the student: '))
        if AdmNo==0000: 
            FinanceSectMenu()
        else: 
            SpecificFinance(AdmNo)
    elif n==3:
            print('\n\n--- ADDING NEW STUDENT FINANCE DATA ---\n\n')
            AdmNo = int(input('Enter Admission number: '))
            Name = input('Enter name of student: ')
            cursor.execute('Select * from tuitionfees where AdmNo='+str(AdmNo))
            verify = cursor.fetchall()
            if verify==[]: 
                AddFinance(AdmNo,Name)
                FinanceSectMenu()
            else: 
                print('Adm No already exists!!!')
                print(tabulate(verify,Financeheader,tablefmt='grid'))
                print('1 --> Update financial data\n' \
                '2 --> Back to main menu')
                choice = int(input('Enter your choice (1-2): '))
                if choice==1: 
                    UpdateFinance()
                elif choice==2: 
                    FinanceSectMenu()

    elif n==4: 
            UpdateFinance()
    elif n==5: 
        TeacherMode()
    else: 
        print('\nWrong input provided, please try again -->\n')
        FinanceSectMenu()
    
#T2.1 || All Student Finance Data 
def AllStudentFinanceData() :

    cursor.execute("SELECT * FROM TuitionFees")
    result = cursor.fetchall()
    Finance = []

    for row in result:
        Finance.append(list(row))
    
    print(tabulate(Finance,Financeheader, tablefmt="grid"))
    

#T2.2 || Specific Student Finance Data
def SpecificFinance(AdmNo) :
    students = getStudentData()
    if students==None: 
        print('DATA NOT FOUND -->')
        FinanceSectMenu()
    else: 
        count=1
        for i in students: 
            if i[0] == AdmNo: 
                StuClass = i[1]
                Fees = fees(StuClass)
                studFinance(AdmNo,Fees)
                ExitMenu(3,4,'previous menu',FinanceSectMenu)
                count=0
                break
            else: 
                count+=1
            
            if count == len(students)+1:
                print('Adm no NOT FOUND')
                ExitMenu(1,2,'previous menu',FinanceSectMenu)

#T2.3 || ADD NEW STUDENT FINANCE DATA

def AddFinance(AdmNo,Name) :
    if AdmNo != 0000: 
        Class = int(input('Enter class of student: '))
        PaidTill = input('Student has paid till  *(YYYY/MM/DD): ')
        Fees = fees(Class)

        present = datetime.now()
        date = datetime.strptime(str(PaidTill), "%Y-%m-%d")
        InMonths = (present.year - date.year) * 12 + (present.month - date.month)
        TuitionFees =  InMonths*Fees

        table = (AdmNo,Name,Class,PaidTill,TuitionFees,InMonths)
        comm = "INSERT INTO tuitionfees values(%s,%s,%s,%s,%s,%s);"

        print('This is the data you have provided')
        print(tabulate([list(table)],Financeheader,tablefmt='grid'))
        cursor.execute(comm,table)
        mydb.commit()
        print('\n Data Entered Successfully \n\n')
       


    elif AdmNo == 0000:
        print('\n Process cancelled. \n\n')
        FinanceSectMenu()

        
#T2.4 || DELETE STUDENT FINANCE DATA

def UpdateFinance() : 
    print('\n\n-- Update STUDENT FINANCE DATA --\n\n')
    print('1 --> Update a student finance data')
    print('2 --> Delete a student finance data')
    print('3 --> Return to previous Menu')
    print('4 --> Exit to Main menu')

    n = int(input("choose an option (1-2) : "))
    if n==1: 
        AdmNo = int(input('Enter Admission Number: '))
        query = "SELECT * FROM tuitionfees WHERE AdmNo=%s"
        cursor.execute(query,(AdmNo,))
        data = cursor.fetchall()

        if data == []:
            print('\nDATA NOT FOUND\n')
            FinanceSectMenu()
        else: 
            print('DATA FOUND')
            print(tabulate(data,Financeheader,tablefmt='grid'))
            print('\nPlease enter new data: \n')
            Name = input("Enter name of student: ")
            Class = int(input("Enter class: "))
            PaidTill = input('Fees Paid till *(YYYY-MM-DD): ')
            Fees = fees(Class)

            present = datetime.now()
            date = datetime.strptime(str(PaidTill), "%Y-%m-%d")
            InMonths = (present.year - date.year) * 12 + (present.month - date.month)
            TuitionFees =  InMonths*Fees

            table = (AdmNo,Name,Class,PaidTill,TuitionFees,InMonths)
            print(tabulate([table],Financeheader,tablefmt='grid'))
            print('This is the new data')
            
            confirm = input('Would you like to cofirm your update (yes/no) : ')
            if confirm.lower() == 'yes': 
                query = "DELETE FROM tuitionfees WHERE AdmNo = %s"
                cursor.execute(query, (AdmNo,))
                query = "INSERT INTO tuitionfees values (%s,%s,%s,%s,%s,%s)"
                cursor.execute(query,table)
                mydb.commit()

                print('\n\n -- DATA ENTERED SUCCESSFULLY -- \n\n')
                FinanceSectMenu()

            elif confirm.lower() =='no' :
                print('\n-- deleting given data --')
                print()
                UpdateFinance()
            else: 
                print('\nWrong option provided, please try again --> \n')
                UpdateFinance()
    
    elif n==2: 
        print('-- DELETING STUDENT FINANCE DATA --')
        AdmNo = int(input('Enter Student Admission Number: '))
        query = 'Select * from tuitionfees where AdmNo=%s'
        cursor.execute(query,(AdmNo,))
        data = cursor.fetchall()
        
        if data == []: 
            print('data not found. please try again --> ')
            UpdateFinance()
        else: 
            print('Data found --> ')
            print(tabulate(data,Financeheader,tablefmt='grid'))
            print('\n please confirm if you want to delete the data')
            print("type 'yes' to confrim")
            print("type 'no' to cancel")
            n = input('(yes/no) -->').lower()

            if n=='yes':
                query = 'DELETE FROM tuitionfees WHERE AdmNo =%s;'
                cursor.execute(query,(AdmNo,))
                mydb.commit()
                print('\n --Data removed succesfully-- \n')
                FinanceSectMenu()
            elif n=='no':
                print('\n Deleting process cancelled --> \n')
                UpdateFinance()
            else: 
                print('Wrong input provided, please try again ==>')
                UpdateFinance()
    elif n==3: 
        FinanceSectMenu()
    elif n==4:
        TeacherMode()

# T3 || GRADING SECTION

# COMMON CODE 
Gradeheader = ['Adm No','Name','Class','No of subjects','Total Marks','Percentage','Grade']

def grade(m):
    if m < 30:
        grade = 'F'
    elif 30 <= m <= 50:
        grade = 'E'
    elif 51 <= m <= 60:
        grade = 'D'
    elif 61 <= m <= 70:
        grade = 'C'
    elif 71 <= m <= 80:
        grade = 'B'
    elif 81 <= m <= 90:
        grade = 'A'
    elif 91 <= m <= 95:
        grade = 'A+'
    else:
        grade = 'S'  
    return grade



def GradingSectMenu() : 
    print('\n\n GRADING SECTION \n')
    print('Choose an option\n' \
    '1--> All Student Grades\n' \
    '2 --> Specific Student Grades\n' \
    '3 --> Add a student grade\n' \
    '4 --> Exit to Main Menu')
    n = int(input("Enter your choice (1-4): "))
    if n==1: 
        query = 'select * from grades'
        cursor.execute(query)
        table = cursor.fetchall()
        print('Details of grades of students are as follows: ')
        print(tabulate(table,Gradeheader,tablefmt='grid'))
        print()
        GradingSectMenu()
    elif n==2:
        AdmNo = specificGrade()
        print('DO you want to update any info: \n')
        print('1 --> Update data of student\n' \
        '2 --> Delete data of student\n'\
        '3 --> Exit to grade Menu\n')
        n = int(input('Enter your choice (1-2) : '))
        if n==1:
            updateGrade(AdmNo)
            GradingSectMenu() 
           
        elif n==2: 
            confirm = input('Are you sure you want to delete data (yes/no) : ').lower()
            if confirm=='yes':
                cursor.execute('DELETE FROM students WHERE AdmNo ='+str(AdmNo))
                mydb.commit()
                print('Data deleted succesfully -->')
                GradingSectMenu()
            elif confirm=='no': 
                print('Why did you click it then... ')
                GradingSectMenu()
            else: 
                print('\nwrong input, try again --> ')
                GradingSectMenu()
    elif n==3: 
        AdmNo = int(input('Enter AdmNo of student: '))
        cursor.execute('Select * from grades where AdmNo='+str(AdmNo))
        verify = cursor.fetchall()
        if verify==[]:
            AddGrade(AdmNo)
        else: 
            print('Given AdmNo Already exists!!')
            print(tabulate(verify,Gradeheader,tablefmt='grid'))
            print('1 --> Update Grade data: \n' \
            '2 --> exit to main menu')
            choice = int(input('Enter your choice: '))
            if choice==1: 
                AddGrade(AdmNo)
                GradingSectMenu()
            elif choice==2: 
                TeacherMode()
            else: 
                print('wrong input -- try again')
                TeacherMode()


       
    elif n==4: 
        TeacherMode()
    
    else: 
        print('Wrong input, please try again --> ')
        GradingSectMenu()

def AddGrade(AdmNo) : 

    Name = input('Enter Name of student: ')
    Class = int(input('Enter class of student: '))
    Subs = int(input('Enter total subjects of student: '))
    Marks = int(input('Enter Total Marks of the student: '))
    p = Marks/(Subs*100) * 100
    grades = grade(p)

    
    t = (AdmNo,Name,Class,Subs,Marks,p,grades)
    print(tabulate([t],Gradeheader,tablefmt='grid'))
    print('\nMake sure all the data entered is correct. \n'\
    '1 --> yes i want to add the data \n' \
    '2 --> NO i want to retry\n ' \
    '3 --> Exit to main menu')
    confirm = int(input('confirm you want to add the data'))
    if confirm==1: 
        query = 'insert into grades values (%s,%s,%s,%s,%s,%s,%s)'
        cursor.execute(query,t)
        mydb.commit()
        print('\nData entered successfully. \n')
        
    elif confirm==2: 
        AddGrade(AdmNo)
    elif confirm==3: 
        TeacherMode()
    else: 
        print('Wrong input --> try again')
        AddGrade(AdmNo)



def updateGrade(AdmNo): 
    Name = input('Enter name of student: ')
    Class = int(input('Enter class of student: '))
    subs = int(input('Enter total number of subjects: '))  
    totalMarks = int(input('Enter total marks of student: '))
    p = (totalMarks/(subs*100))*100
    g = grade(totalMarks)

    info = (Name,Class,subs,totalMarks,p,g,AdmNo)
    query = 'update grades set Name=%s,Class=%s,Subs=%s,Marks=%s,Percentage=%s,Grades=%s where AdmNo=%s'
    cursor.execute(query,info)
    mydb.commit()

    print('\nData updated successfully!! \n\n')
    print(tabulate([AdmNo,Name,Class,subs,totalMarks,p,g],Gradeheader,tablefmt='grid'))
           

               
def specificGrade():
    AdmNo = int(input('Enter Admission Number of Student: '))
    cursor.execute('Select * from grades where AdmNo='+str(AdmNo))
    data = cursor.fetchall()
    print(tabulate(data,Gradeheader,tablefmt='grid'))
    return AdmNo
 

#T4 || ANALYSIS SECTION 
def analysisSect() :
    print('\n\n Analysis Section \n')
    print('This section is used to see the average mark of each class obtained and based on it suggest what the teacher should do.\n')
    s = int(input('Enter Which class you want to analize: '))
    cursor.execute('select SUM(Marks),COUNT(Marks) from grades where Class='+str(s))
    data = cursor.fetchall()
    Marks,Length = data[0][0],data[0][1] * 500
    avg = (Marks/Length) *100
    print('The average marks of class',s,' is : ',avg)
    rate = analysis(avg)
    print('rating: \n',rate)
    print('would you like to analize another class?\n' \
    '1 --> yes\n' \
    '2 --> No, Exit to Main menu')
    n = int(input('Enter your choice : '))
    if n==1: 
        analysisSect()
    elif n==2: 
        TeacherMode()
    else: 
        print('\nWrong input, please try again --> ')
        TeacherMode()

def analysis(m): 
    if m < 30:
        avg = 'F --> FOCUS. the class has a majority of failed students.'
    elif 30 <= m <= 50:
        avg = 'E --> FOCUS. the class is barely passing.'
    elif 51 <= m <= 60:
        avg = 'D --> MORE EFFORTS. the class is below average.'
    elif 61 <= m <= 70:
        avg = 'C --> GOOD. the class is above average'
    elif 71 <= m <= 80:
        avg = 'B --> VERY GOOD. the class is doing amazing.'
    elif 81 <= m <= 90:
        avg = 'A --> OUTSTANDING. the class is doesnt need you anymore'
    elif 91 <= m <= 95:
        avg = 'A+ --> SPECTACULAR. the class is in its best position'
    else:
        avg = 'S --> retire.'  
    return avg


# T5 || VIEW SUGGESTIONS 

def viewSuggestions() : 
    print('\n --- SUGGESTION SECTION ---\n')
    Sheader = ['Adm No','Name','Class','SUggestion']
    cursor.execute('select * from suggestions')
    table = cursor.fetchall()
    print(tabulate(table,Sheader,tablefmt='grid'))
    print('\nchoose an option: \n' \
    '1 --> Delete a suggestion\n' \
    '2 --> Exit to main menu\n')
    n = int(input('Enter your choice: '))
    if n==1: 
        AdmNo = int(input('Enter the AdmNo of suggestion to be deleted: '))
        confirm = input('Are you sure you want to delete: (yes/no): ')
        if confirm=='yes': 
            cursor.execute('DELETE from Suggestions where AdmNo='+str(AdmNo))
            print('\nDeleted succesfully. --> \n')
            viewSuggestions()
        
        else: 
            viewSuggestions()
    elif n==2: 
        TeacherMode()


# STUDENT MODE 

def StudentModeID(roll) :
    students = getStudentData()
    count = 1
    for i in students:
        if i[0] == roll: 
            print('Data of Adm No:',roll,' found.')
            print(i[0])
            pop = [i]
            StudentMenu(roll)
            count=1
            break
        else : 
            count += 1
    if count == len(students)+1: 
            print("-- Data Not Found --")
            print('\nPlease Try again -->\n')
            roll = int(input("Enter student Adm no: "))
            StudentModeID(roll)
    print()

def StudentMenu(AdmNo) :
    print('\n\n--- Student Main Menu ---\n')
    cursor.execute('select * from allstudentinfo where AdmNo='+str(AdmNo))
    stud = cursor.fetchall()
    print(tabulate(stud,header,tablefmt='grid'))


    print('\nChoose any of the following: ')
    print('1 --> View/Update Financial data\n' \
    '2 --> Analyze your grades\n' \
    '3 --> Suggest or Report changes\n' \
    '4 --> Exit')

    choice = int(input("Choose an option: "))
    if choice == 1: 
        cursor.execute('select * from tuitionfees where AdmNo='+str(AdmNo))
        tab = cursor.fetchall()
        print(tabulate(tab,Financeheader,tablefmt='grid'))
        print()
        StuClass = int(input('Enter the class of the student: '))
        Fees = fees(StuClass)
        InMonths,TuitionFees,PaidTill = studFinance(AdmNo,Fees)
        printFinance(InMonths,TuitionFees,PaidTill,AdmNo)
        print('\n\n Would you like to update the fees paid? ')
        print('\n1 --> Yes, proceed to payment menu\n' \
        '2 --> No, Return to Finance Section Menu\n')
        n = int(input('Choose an option: '))
        if n==1:
            PaymentMenu(PaidTill,AdmNo)
        elif n==2: 
            StudentMenu(AdmNo)
    elif choice==2: 
        print('\n -- Analize Section --\n')
        cursor.execute('select * from grades where AdmNo='+str(AdmNo))
        gradestud = cursor.fetchall()
        print(tabulate(gradestud,Gradeheader,tablefmt='grid'))
        m,p,g = gradestud[0][4],gradestud[0][5],gradestud[0][6]
        print('Marks --> ',m,'\nPercentage --> ',p,'\nGrade --> ',g)
        if g=='S':
            r = 'Execellent performance'
        elif g=='A+': 
            r = 'Execellent performance'
        elif g=='A': 
            r = 'Wonderful Performance, just a little room to improve'
        elif g=='B':
            r = 'Very good, need to focus a bit more.'
        elif g=='C':
            r = 'good, need to focus well'
        elif g=='D':
            r = 'urgent focus is needed'
        elif g=='F':
            r = 'YOU NEED TO LOCK IN'
        else: 
            r = 'Incorrect Data'
        print("After analyzation: ")
        print(r)
        print('\n1 --> Exit to main menu\n2 --> Suggest changes')
        n = int(input('Enter your choice: '))
        if n==1:
            StudentMenu(AdmNo)
        elif n==2: 
            suggestion(AdmNo)
        else:
            print('Wrong input, heading towards --> Main Menu')
            StudentMenu(AdmNo)
    elif choice==3: 
        suggestion(AdmNo)
    elif choice==4: 
        MainPage()
    else: 
        print('Wrong input --> ')
        StudentMenu(AdmNo)



# S1 || STUDENT FINANCE: 
def studFinance(AdmNo,Fees) :
    code = 'SELECT * FROM TuitionFees WHERE AdmNo='+str(AdmNo)
    cursor.execute(code)
    res =  cursor.fetchall()
    for i in res:
        PaidTill = i[3]
        date = datetime.strptime(str(PaidTill), "%Y-%m-%d")
      
    
    present = datetime.now()

    InMonths = (present.year - date.year) * 12 + (present.month - date.month)
    TuitionFees =  InMonths*Fees

    return InMonths,TuitionFees,PaidTill
    
def printFinance(InMonths,TuitionFees,PaidTill,AdmNo) : 
    if InMonths<0: 
        print('Fees paid in advance for:', abs(InMonths),'months')
        print('Student have paid till: ',PaidTill)
        print('DONT PAY US MORE!!')
       
    else: 
        print("Months left to pay:", InMonths)
        print('That will be : ', TuitionFees)

        if InMonths>12 : 
            AdditionalFees = round(InMonths/6,0) + 500
        else: 
            AdditionalFees = 0
        print('Additional fees include: ', AdditionalFees)
        print('Total: ', TuitionFees + AdditionalFees)
   
    

def PaymentMenu(PaidTill,AdmNo) : 
    print('--- PAYMENT MENU ---\n')
    print('1 --> Pay in terms of Months\n' \
    '2 --> Pay in terms of Money (number)' \
    '3 --> Cancel and exit to Main Menu')
    n = int(input('Choose an option: '))
    if n==1: 
        month = int(input('How many months: '))
        print('Are you sure? your paying for : ',month,'month/s')
        confirm = int(input("\n1 --> Yes confirm\n" \
        "2 --> No, retry\n" \
        "3 --> Cancel payment"))
        if confirm==1:
            NewMonth = PaidTill.month + month
            new_year = PaidTill.year + (NewMonth - 1) // 12
            NewMonth = (NewMonth - 1) % 12 + 1

            NewPaidTill = PaidTill.replace(year=new_year, month=NewMonth)
            print('your new payment is upto: ',NewPaidTill)
            code = 'SELECT * FROM TuitionFees WHERE AdmNo='+str(AdmNo)
            cursor.execute(code)
            res =  cursor.fetchall()
            for i in res: 
                oldnum = i[4]
                if oldnum==None: 
                    oldnum = 0
                newnum = str(oldnum + 1)

            paidstr = "update tuitionfees set Paid_till='"+str(NewPaidTill)+"',NumOfPay="+newnum+" where AdmNo="+str(AdmNo)+';'
            cursor.execute(paidstr)
            mydb.commit()

            print('\nYour new updated data will be: \n')
            UpdatedTable = 'select * from tuitionfees where AdmNo='+str(AdmNo)
            cursor.execute(UpdatedTable)
            res = cursor.fetchall()
            print(tabulate(res,Financeheader,tablefmt='grid'))
            ExitMenuStud(1,0,'finance section',StudentMenu,AdmNo)
        elif n==2: 
            PaymentMenu()
        elif n==3: 
            StudentMenu()

    elif n==2: 
        print('\nYou chose to pay with money mode -->\n')
        

        code = 'select * from tuitionfees where AdmNo=%s'
        cursor.execute(code,(AdmNo,))
        data = cursor.fetchall()
        for i in data: 
            Class = i[2]
            paidTill = str(i[3])
            feesleft = i[4]
            numOfPay = i[5]

            Fees = fees(Class)
            
        print('since your in class ',Class,' --> that will be: ',feesleft)
        money = int(input("Enter the amount of money you want to play: "))
        NewMonth = money//Fees
        rem = money%Fees
        print(paidTill)

        def add_months_simple(orig_date, months_to_add):
            year = orig_date.year + (orig_date.month + months_to_add - 1) // 12
            month = (orig_date.month + months_to_add - 1) % 12 + 1
            day = orig_date.day
            return datetime(year, month, day)
        
        original_date = datetime.strptime(paidTill, '%Y-%m-%d')
        new_date = add_months_simple(original_date, NewMonth)
        print('Your new payment date will be: ',new_date.strftime('%Y-%m-%d'))
        print('you are paying for: ',NewMonth, 'month/s')
        print('your left over will be: ', rem)

        confirm = input('DO you want to finsih the payment (yes/no): ').lower()

        if confirm=='yes':
            numOfPay += 1
            adding = (new_date,numOfPay,AdmNo)
            query = 'update tuitionfees set Paid_Till=%s,numOfPay=%s where AdmNo=%s'
            cursor.execute(query,adding)
            mydb.commit()
            print('\n payment completed successfully\n\n')
            StudentMenu(AdmNo)
        elif confirm=='no':
            print('\npayment cancelled. --> ')
            StudentMenu(AdmNo)
        else: 
            print('\nWrong input. Payment cancelled. Try again -->')
            StudentMenu(AdmNo)
    elif n==3 : 
        StudentMenu(AdmNo)
    else: 
        print('\n wrong input, try again --> ')
        StudentMenu(AdmNo)       

        
def suggestion(AdmNo) :
    print('General Instruction to follow: ')
    print('1. Your suggestions must be less than 150 characters.\n' \
    '2. Your teacher will review and update if anything is required.\n' \
    '3. If NOT answered, you may contact your teacher in school.\n\n')
    print('Type 0000 to cancel')
    Name = input('Enter Name of student: ')
    if Name!=0000:
        Class = int(input('Enter class of student: '))
        Suggestion = input('Enter your suggestion (150 characters only): ')
        if len(Suggestion) > 150: 
            print('Information provided exceeded 150 characters, please try again -->')
            suggestion()
        else:
            t = (AdmNo,Name,Class,Suggestion)
            cursor.execute('insert into suggestions values (%s,%s,%s,%s)',t)
            mydb.commit()
            print('\nSuggestion Sent successfully\n')
            StudentMenu(AdmNo)


    elif Name==0000:
        print('Suggestion cancelled')
        StudentMenu(AdmNo)       

    

def ExitMenuStud(n,n2,backMenu,f1,AdmNo) :
    if n2==0: 
        print(n, '--> Exit to Main Menu')
        inp= int(input('\nChoose an option: '))
        if inp==n:
            StudentMenu(AdmNo)
        else: 
            ExitMenu(n,n2,backMenu,f1)
    else: 
        print(n ,' --> Return to ', backMenu,"\n",
            n2, ' --> Exit to Main Menu')
        
        inp= int(input('\nChoose an option: '))
        if inp==n: 
            f1()
        elif inp==n2:
            StudentMenu(AdmNo)
        else: 
            ExitMenu(n,n2,backMenu,f1)

MainPage()
