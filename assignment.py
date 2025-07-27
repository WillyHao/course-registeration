import re #to be used for check_courseID_format function


class CancelException(Exception):
  pass

def get_input(prompt):
  response = input(prompt)
  if response.strip().upper() == "CANCEL":
    raise CancelException()
  return response


def show_options(): #defining a function to display the options
  print("Here are the options available:")
  print("1) Add a new student")
  print("2) Add a new course")
  print("3) Enrol in a course")
  print("4) Drop a course")
  print("5) View available courses")
  print("6) View student information")
  print("7) View enrolment information")
  print("8) Remove a student")
  print("9) Remove a course")
  print("10) Exit")
  print("You may type 'CANCEL' at any time to return to this menu.")
available_options = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"] #the list contains the acceptable inputs from the user


def show_more_options():
  print("What else would you like to do?")

    
def input_option(): #defining a function to get input from user and validate the input
  x=input("Please select the option you want by typing the corresponding number: ")
  while x not in available_options: #while loop to check whether the input is acceptable
    x=input("Invalid option. Please select the option again: ")
  return x


def cancel():
  print("\nYou have canceled the operation.")
  show_more_options()
  show_options()
  

def append_file(filename, column1, column2, column3, data1, data2, data3): #defining a function to append data to a file
  new_line=f"{column1}: {data1} | {column2}: {data2} | {column3}: {data3}\n"
  with open(filename, "a") as file: 
    file.write(new_line)


def append_students_file(column1, column2, column3, data1, data2, data3, filename="students.txt"): #defining a function to append data to students.txt file
  new_line=f"{column1}: {data1} | {column2}: {data2} | {column3}: +60-{data3}\n"
  with open(filename, "a") as file: 
    file.write(new_line)


def read_file(filename): #defining a function to read data from a file
  with open(filename, "r") as file:
    content=file.read()
  return content


def check_file(filename, column_name, input, end_delimiter="|"): #defining a function to check whether a string is found in a file
  with open(filename, "r") as file:
    for line in file:
      if column_name in line:
        after_keyword=line.split(column_name)[1].strip()
        target_value=after_keyword.split(end_delimiter)[0].strip()
        if target_value == input:
            return True
  return False


def check_courseID_format(input): #defining a function to check whether the input is in the correct format
  pattern = r'^[A-Za-z]{3}\d{4}$'
  return bool(re.fullmatch(pattern, input))


def check_available_seats(input, filename="courses.txt"): #defining a function to check the available seats in a specific course 
  available_seats=[]
  with open(filename, "r") as file:
    for line in file:
      if input in line:
        if "Available Seats: " in line:
          available_seats.append(line.split("Available Seats: ")[1].strip())
  return available_seats[0]


def check_enrolment(input1, input2, filename="enrolments.txt"): #defining a function to check whether a student is enrolled in a specific course
  with open(filename, "r") as file:
    for line in file:
      columns = line.strip().split(" | ")
      if len(columns) >= 2:
        student_col = columns[0]
        course_col = columns[1]
        sid = student_col[len("Student ID:"):].strip() if student_col.startswith("Student ID:") else ""
        cid = course_col[len("Course ID:"):].strip() if course_col.startswith("Course ID:") else ""
        if sid == input1 and cid == input2:
          return True
  return False


def return_enrolled_courses(input, filename="enrolments.txt"): #defining a function to return the list of courses a student has enrolled in
  enrolled_courses=[]
  with open(filename, "r") as file:
    for line in file:
      columns = line.strip().split(" | ")
      if len(columns) >= 2:
          student_col = columns[0]
          course_col = columns[1]
          sid = student_col[len("Student ID:"):].strip() if student_col.startswith("Student ID:") else ""
          cid = course_col[len("Course ID:"):].strip() if course_col.startswith("Course ID:") else ""
          if sid == input:
            enrolled_courses.append(cid)
  return enrolled_courses


def remove_enrolment(input1, input2, filename="enrolments.txt"): #defining a function to remove a student's enrolment record in a specific course
  filtered_lines=[]
  with open(filename, "r") as file:
    for line in file:
      columns = line.strip().split(" | ")
      if len(columns) >= 2:
        student_col = columns[0]
        course_col = columns[1]
        sid = student_col[len("Student ID:"):].strip() if student_col.startswith("Student ID:") else ""
        cid = course_col[len("Course ID:"):].strip() if course_col.startswith("Course ID:") else ""
        if sid != input1 or cid != input2:
          filtered_lines.append(line)
  with open(filename, "w") as file:
    file.writelines(filtered_lines)


def force_remove_enrolment(column_name, input, filename="enrolments.txt", end_delimiter="|"): #defining a function to remove lines of data that contains a specific ID
  filtered_lines=[]
  with open(filename, "r") as file:
    for line in file:
      if column_name in line:
        after_keyword=line.split(column_name)[1].strip()
        target_value=after_keyword.split(end_delimiter)[0].strip()
        if target_value != input:
          filtered_lines.append(line)
  with open(filename, "w") as file:
    file.writelines(filtered_lines)


def remove_student(column_name, input, filename="students.txt", end_delimiter="|"): #defining a function to remove a specific student's data from the students.txt file
  filtered_lines=[]
  with open(filename, "r") as file:
    for line in file:
      if column_name in line:
        after_keyword=line.split(column_name)[1].strip()
        target_value=after_keyword.split(end_delimiter)[0].strip()
        if target_value != input:
          filtered_lines.append(line)
  with open(filename, "w") as file:
    file.writelines(filtered_lines)


def remove_course(column_name, input, filename="courses.txt", end_delimiter="|"): #defining a function to remove a specific course's data from the courses.txt file
  filtered_lines=[]
  with open(filename, "r") as file:
    for line in file:
      if column_name in line:
        after_keyword=line.split(column_name)[1].strip()
        target_value=after_keyword.split(end_delimiter)[0].strip()
        if target_value != input:
          filtered_lines.append(line)
  with open(filename, "w") as file:
    file.writelines(filtered_lines)


def update_seats(input, operation, filename="courses.txt"): #defining a function to update the available seats in a specific course
  with open(filename, "r") as file:
    lines = file.readlines()
  updated_lines = []
  for line in lines:
    line = line.strip()
    columns = line.split(" | ")
    found_course = False
    for col in columns:
      if col.startswith("Course ID:"):
        course_val = col[len("Course ID:"):].strip()
        if course_val == input:
          found_course = True
          break
    if found_course:
      new_columns = []
      for col in columns:
        if col.startswith("Available Seats:"):
          seats_str = col[len("Available Seats:"):].strip()
          seats = int(seats_str)
          if operation.lower() == "add":
            seats += 1
          elif operation.lower() == "subtract":
            seats -= 1
          new_columns.append(f"Available Seats: {seats}")
        else:
          new_columns.append(col)
      updated_line = " | ".join(new_columns)
    else:
      updated_line = line 
    updated_lines.append(updated_line + "\n")
  with open(filename, "w") as file:
    file.writelines(updated_lines)


print("This is the Course Registration System.")
show_options()
option=input_option()


while option!="10": #while loop to keep the program running until the user wants to exit
  try:
    if option=="1": 
      print("\nYou have selected to add a new student.")
  
      student_ID=get_input("Please enter the student ID (e.g. 12345678): ")
      while not student_ID.isdigit() or len(student_ID)!=8 or check_file("students.txt", "Student ID: ", student_ID): #while loop for input validation
        if not student_ID.isdigit():
          student_ID=get_input("The ID must only contain digits. Please re-enter the student ID (e.g. 12345678): ")
        elif len(student_ID)!=8:
          student_ID=get_input("The ID must be 8 digits long. Please re-enter the student ID (e.g. 12345678): ")
        elif check_file("students.txt", "Student ID: ", student_ID):
          student_ID=get_input("This ID is already in use. Please enter a different ID (e.g. 12345678): ")
      
      student_name=get_input("Please enter the student's name: ")
        
      contact=get_input("Please enter the student's contact number (e.g. +60-123456789): +60-")
      while len(contact)!=9 or not contact.isdigit() or check_file("students.txt", "Contact Number: +60-", contact): #while loop for input validation
        if len(contact)!=9:
          contact=get_input("The contact number must be 9 digits long. Please re-enter the student's contact number (e.g. +60-123456789): +60-")
        elif not contact.isdigit():
          contact=get_input("The contact number must only contain digits. Please re-enter the student's contact number (e.g. +60-123456789): +60-")
        elif check_file("students.txt", "Contact Number: +60-", contact):
          contact=get_input("This contact number is already in use. Please enter a different contact number (e.g. +60-123456789): +60-")
      
      append_students_file("Student ID", "Student Name", "Contact Number", student_ID, student_name, contact)
      print("\nStudent added successfully.")
  
    
    
    elif option=="2":
      print("\nYou have selected to add a new course.")
      
      course_ID=get_input("Please enter the course ID in the format of XXX0000 (e.g. CSC1024): ")
      while not check_courseID_format(course_ID) or check_file("courses.txt", "Course ID: ", course_ID): #while loop for input validation
        if not check_courseID_format(course_ID):
          course_ID=get_input("The ID is not in the correct format. Please re-enter the course ID in the format of XXX0000 (e.g. CSC1024): ")
        elif check_file("courses.txt", "Course ID: ", course_ID):
          course_ID=get_input("This ID is already in use. Please enter a different ID in the format of XXX0000 (e.g. CSC1024): ")
      
      course_name=get_input("Please enter the course name: ")
      
      while True: #while loop for input validation
        available_seats=get_input("Please enter the available seats for this course: ")
        try:
          value = int(available_seats) 
          if value > 0:
            append_file("courses.txt", "Course ID", "Course Name", "Available Seats", course_ID, course_name, value)
            print("\nCourse added successfully.")
            break
          else:
              print("The available seats must be a positive integer. Please try again.")
        except ValueError:
          print("The available seats must be a positive integer. Please try again.")
  
  
    
    elif option=="3":
      print("\nYou have selected to enrol in a course.")
      
      student_ID=get_input("Please enter the student ID (e.g. 12345678): ")
      while not check_file("students.txt", "Student ID: ", student_ID): #while loop for input validation
        student_ID=get_input("This student ID does not exist. Please re-enter the student ID (e.g. 12345678): ")
      
      course_ID=get_input("Please enter the course ID in the format of XXX0000 (e.g. CSC1024): ")
      while not check_file("courses.txt", "Course ID: ", course_ID) or check_available_seats(course_ID)=="0" or check_enrolment(student_ID, course_ID): #while loop for input validation
        if not check_file("courses.txt", "Course ID: ", course_ID):
          course_ID=get_input("This course ID does not exist. Please re-enter the course ID in the format of XXX0000 (e.g. CSC1024): ")
        elif check_available_seats(course_ID)=="0":
          course_ID=get_input("This course has no available seats. Please enter a different course ID in the format of XXX0000 (e.g. CSC1024): ")
        elif check_enrolment(student_ID, course_ID):
          course_ID=get_input("This student is already enrolled in this course. Please enter a different course ID in the format of XXX0000 (e.g. CSC1024): ")
      
      enrolment_date=get_input("Please enter the enrolment date (DDMMYYYY): ")
      while not enrolment_date.isdigit() or len(enrolment_date)!=8: #while loop for input validation
        if not enrolment_date.isdigit():
          enrolment_date=get_input("The date must only contain digits. Please re-enter the enrolment date (DDMMYYYY): ")
        elif len(enrolment_date)!=8:
          enrolment_date=get_input("The date must be 8 digits long. Please re-enter the enrolment date (DDMMYYYY): ")
  
      update_seats(course_ID, "subtract")
      append_file("enrolments.txt", "Student ID", "Course ID", "Enrolment Date", student_ID, course_ID, enrolment_date)
      print("\nStudent enrolled into course successfully.")
  
    
  
    elif option=="4":
      print("\nYou have selected to drop a course.")
      
      student_ID=get_input("Please enter the student ID (e.g. 12345678): ")
      while not check_file("students.txt", "Student ID: ", student_ID): #while loop for input validation
          student_ID=get_input("This student ID does not exist. Please re-enter the student ID (e.g. 12345678): ")
      
      course_ID=get_input("Please enter the course ID in the format of XXX0000 (e.g. CSC1024): ")
      while not check_file("courses.txt", "Course ID: ", course_ID) or not check_enrolment(student_ID, course_ID): #while loop for input validation
        if not check_file("courses.txt", "Course ID: ", course_ID):
          course_ID=get_input("This course ID does not exist. Please re-enter the course ID in the format of XXX0000 (e.g. CSC1024): ")
        elif not check_enrolment(student_ID, course_ID):
          course_ID=get_input("This student is not enrolled in this course. Please enter a different course ID in the format of XXX0000 (e.g. CSC1024): ")
  
      update_seats(course_ID, "add")
      remove_enrolment(student_ID, course_ID)
      print("\nStudent dropped from course successfully.")
          
  

    elif option =="5":
      print("\nYou have selected to view available courses.")
      print(read_file("courses.txt"))
  
  
    
    elif option=="6":
      print("\nYou have selected to view student information.")
      print(read_file("students.txt"))



    elif option=="7":
      print("\nYou have selected to view enrolment information.")
      print(read_file("enrolments.txt"))


    
    elif option=="8":
      print("\nYou have selected to remove a student.")
      student_ID=get_input("Please enter the student ID (e.g. 12345678): ")
      while not check_file("students.txt", "Student ID: ", student_ID): #while loop for input validation
        student_ID=get_input("This student ID does not exist. Please re-enter the student ID (e.g. 12345678): ")
      enrolled_courses=return_enrolled_courses(student_ID)
      for ID in enrolled_courses:
        update_seats(ID, "add")
      remove_student("Student ID: ", student_ID)
      force_remove_enrolment("Student ID: ", student_ID)
      print("\nStudent removed successfully.")



    elif option=="9":
      print("\nYou have selected to remove a course.")
      course_ID=get_input("Please enter the course ID in the format of XXX0000 (e.g. CSC1024): ")
      while not check_file("courses.txt", "Course ID: ", course_ID): #while loop for input validation
        course_ID=get_input("This course ID does not exist. Please re-enter the course ID in the format of XXX0000 (e.g. CSC1024): ")
      remove_course("Course ID: ", course_ID)
      force_remove_enrolment("Course ID: ", course_ID)
      print("\nCourse removed successfully.")

  
      
  except CancelException:
    cancel()
    option=input_option()
    continue

  
  show_more_options()
  show_options()
  option=input_option()

print("You have exited the program.")
