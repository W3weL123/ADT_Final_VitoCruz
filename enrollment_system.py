print("Enrollment System VEr 1.1")

name = input("Enter Full Name: ")
address = input("Enter Address: ")
age = int(input("Enter Age: "))

courses = ["BSIT", "BSCS", "BSIS"]
print("\nAvailable Courses:")
for i, course in enumerate(courses, 1):
	print(f"{i}. {course}")

course_choice = int(input("Select course (1-3): "))
selected_course = courses[course_choice - 1]

subjects = []
num_subjects = int(input("\nEnter number of subjects: "))

rate_per_subject = 1500

for i in range(num_subjects):
	subject = input(f"Enter subject {i+1}: ")
	subjects.append(subject)

total_payment = num_subjects * rate_per_subject

print("\n=== Enrollment Summary ===")
print("Name:", name)
print("Address:", address)
print("Age:", age)
print("Course:", selected_course)
print("Subjects:", ", ".join(subjects))
print("Total Payment: Pesos", total_payment)
