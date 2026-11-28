# M13P2 Module 13 Patrick Chang 11/28/2026

#define variables
def calc_class_averages(grades_dict):
    total1 = 0
    total2 = 0
    total3 = 0

    for name in grades_dict:
        grade_list = grades_dict[name]
        total1 = total1 + grade_list[0]
        total2 = total2 + grade_list[1]
        total3 = total3 + grade_list[2]

    count = len(grades_dict)
    class_averages = [total1 / count, total2 / count, total3 / count]
    return class_averages


def main():
    #students and grades
    grades_dict = {
        "Bob": [80, 85, 90],
        "Rob": [92, 96, 99],
        "Mark": [70, 90, 85],
        "Wade": [60, 70, 77],
        "Joe": [92, 94, 96]
    }

    #output student names and averages
    print("Student\t\tAverage")
    print("------------------------")

    for name in grades_dict:
        grade_list = grades_dict[name]
        avg = sum(grade_list) / 3
        print(name, "\t\t", round(avg, 1))

    print()

    #calculation of average
    averages = calc_class_averages(grades_dict)

    #outputs
    print("Grade\t\tClass Average")
    print("-----------------------------")
    print("Grade 1\t\t", round(averages[0], 1))
    print("Grade 2\t\t", round(averages[1], 1))
    print("Grade 3\t\t", round(averages[2], 1))


main()