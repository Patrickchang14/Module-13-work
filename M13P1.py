# M13P1 Module 13 Patrick Chang 11/28/2026

#define variables
def main():
    #students and grades
    grades = {
        "Joe": 80,
        "Bob": 90,
        "Rob": 95,
        "Mark": 85,
        "Wade": 100
    }

    #output column headers
    print("Student Name\tGrade")
    print("----------------------")

    total = 0

    #output each student and grades
    for name in grades:
        print(name, "\t\t", grades[name])
        total = total + grades[name]

    #outputs
    average = total / len(grades)
    print("----------------------")
    print("Class Average:\t", round(average, 2))

main()