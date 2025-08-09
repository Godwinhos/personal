'''Write a program that:

Asks the user for:

Name

Exam score (0–100)

Project score (0–100)

Attendance percentage (0–100)

Rules:

Pass requirement:

Exam score must be ≥ 50

Project score must be ≥ 40

Attendance must be ≥ 75%

If any is below, student fails.

Scholarship eligibility (only if passed):

If Exam ≥ 80 and Project ≥ 70 and Attendance ≥ 90% → "Full Scholarship"

Else if Exam ≥ 70 and Project ≥ 60 → "Partial Scholarship"

Else → "No Scholarship"

After checking one student, ask if you want to enter another.

If yes, loop again.

If no, stop.

Store all results in a list as dictionaries:

python
Copy
Edit
[
  {"name": "John", "result": "Pass", "scholarship": "Partial"},
  {"name": "Mary", "result": "Fail", "scholarship": "None"}
]
At the end, print the full list.
'''
record = []
while True:
    name = input("enter your name: ")
    while True:
        exams_score = float(input("enter your exams score: "))
        if 0 <= exams_score <=100:
            break
            print("invalid score")
           
    while True:
        project_score = float(input("enter your project score: "))
        if 0 <= project_score <= 100:
            break
            print("invalid input, input must be between 0-100")
            

    while True:
        attendance = float(input("enter your attendance percentage: "))
        if 0 <= attendance <=100:
            break
            print("invalid attendance it must be range of 0-100")
    if exams_score >= 50:
        if project_score >=40:
            if attendance >= 75:
                result = "pass" 
                if exams_score >= 80 and project_score >=70 and attendance >= 90:
                    scholarship = "full scoholarsip"
                elif exams_score >70 and project_score >=60:
                    scholarship = "partial scholarship"
                else:
                     scholarship = "no scholarship"
            else:
                result="fail"
                scholarship = "no scholarship"
        else:
            result="fail"
            scholarship =  "no scholarship"
    else:
        result="fail"
        scholarship = "no scholarship"
    record.append({"name": name, "result": result, "scholarship": scholarship})
    print(record)

