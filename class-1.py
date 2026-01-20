students = ["Max", "Ayaan", "Charles", "Sarah", "Katie"]
marks = [97, 43, 46, 46, 45]

total_students = len(students)
total_marks = sum(marks)
avg = total_marks / total_students
high = max(marks)
low = min(marks)

topper_index = marks.index(high)
topper = students[topper_index]

below_avg = []

for i in range(total_students):
	if marks[i] < avg:
		below_avg.append(students[i])

print("No. of students:", total_students)
print("Total marks:", total_marks)
print("Average marks:", avg)
print("Top performer:", topper, "-", high)
print("Below average:", below_avg)

if avg >= 75:
	print("Class performance good")
else:
	print("Class performance not good")