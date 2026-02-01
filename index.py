import matplotlib.pyplot as plt
students = ["sanjay", 'rahul', 'karan', 'wasim ',"ramesh","ajay","sartaj","priya"]
student_marks = [35,50,20,45,25,40,25,40]
mark_perc = []
for x in student_marks:
    res = (x/50)*100
    mark_perc.append(res)
print(mark_perc)
def  mark_line_chart():
    plt.plot(students,student_marks)
    plt.title("Student Marks graphs")
    plt.xlabel("Students")    
    plt.ylabel("Marks Obtained")
    plt.show()
mark_line_chart()
def mark_bar_chart():
    plt.bar(students,mark_perc)
    plt.title("Student Marks Bar Chart")
    plt.xlabel("Students")    
    plt.ylabel("Marks Obtained")
    plt.show()
mark_bar_chart() 