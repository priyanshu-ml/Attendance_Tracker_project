import csv
class College:
    studentsFile = 'students.csv'
    attendanceFile = 'attendance.txt'
    def __init__(self):
        self.studentList = {}
        self.loadStudents()

    def addStudent(self):
        self.loadStudents() 
        name = input('Enter name:') 
        roll = int(input('Enter roll number:'))
        if roll in self.studentList: 
            print('Roll number exists.')
            return
        self.studentList[roll] = name
        self.saveStudents()  

    def alterStudent(self, roll):
        self.loadStudents()
        if roll not in self.studentList:
            print('Roll number doesn\'t exist.') 
            return
        self.studentList[roll] = input('Enter new name:') 
        self.saveStudents()

    def removeStudent(self, roll):
        self.loadStudents() 
        if roll in self.studentList:
            del self.studentList[roll]
            self.saveStudents()

    def markAttendance(self, date):
        self.loadStudents()
        records = self.loadAttendance()
        if date in records:
            print('Attendance already marked.')
            return 
        records[date] = {}
        print('Enter A to mark absent')
        for roll in self.studentList:
            name = self.studentList[roll]
            status = input(f'{name} ({roll}): ').lower()
            records[date][roll] = 'Absent' if status == 'a' else 'Present'
        self.saveAttendance(records) 

    def viewAttendance(self, date):
        self.loadStudents()
        records = self.loadAttendance()
        if date not in records:
            print('No record found.')
            return
        print(date)
        for roll in records[date]:
            name = self.studentList[roll]
            print(name, roll, records[date][roll])

    def loadStudents(self):
        try:
            self.studentList = {}
            with open(self.studentsFile, 'r') as file:
                reader = csv.reader(file)
                print()
                for row in reader:
                    if not row:
                        continue
                    name, roll = row
                    self.studentList[int(roll)] = name
                print(self.studentList)
        except:
            print()
            pass

    def saveStudents(self):
        with open(self.studentsFile, 'w', newline='') as file:
            writer = csv.writer(file)
            for roll in self.studentList:
                writer.writerow([self.studentList[roll], roll])

    def loadAttendance(self):
        records = {}
        try:
            file = open(self.attendanceFile, 'r')
            for line in file:
                date, roll, status = line.strip().split(',')
                if date not in records:
                    records[date] = {}
                records[date][int(roll)] = status
            file.close()
        except:
            pass
        return records 
    def saveAttendance(self, records): 
        file = open(self.attendanceFile, 'w')
        for date in records:
            for roll in records[date]:
                file.write(f'{date},{roll},{records[date][roll]}\n')
        file.close()
college = College()
while True:
    print('1. Add student')
    print('2. Alter student')
    print('3. Remove student')
    print('4. Mark attendance')
    print('5. View attendance')
    print('6. Exit')
    choice = int(input('Enter choice:'))
    if choice == 1:
        college.addStudent()
    elif choice == 2:
        roll = int(input('Enter roll number:'))
        college.alterStudent(roll)
    elif choice == 3:
        roll = int(input('Enter roll number:'))
        college.removeStudent(roll)
    elif choice == 4:
        date = input('Enter date (dd.mm.yyyy):')
        college.markAttendance(date)
    elif choice == 5:
        date = input('Enter date (dd.mm.yyyy):')
        college.viewAttendance(date)
    elif choice == 6:
        break  