def calculate_average(students):

    total = 0

    for s in students:
        total += s.marks

    return total/len(students)

def find_topper(students):

    topper = 0

    for s in students:
        topper = max(s.marks, topper)

    return topper


