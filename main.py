def project_submit(students: list, submissions: list):
    
    student_set = set(students)

    submitted_set = {name for name in submissions if name in students}

    missing_students = [name for name in students if name not in submitted_set]

    total_count = len(students)
    submitted_count = len(submitted_set)
    missing_count = len(missing_students)


    print(f"전체 학생: {total_count}명")
    print(f"제출 학생: {submitted_count}명")
    print(f"미제출 학생: {missing_count}명")
    print(f"미제출자 명단: {', '.join(missing_students) if missing_students else '없음'}")

students = ["민수", "지연", "수빈", "도윤"]
submissions = ["지연", "지연", "수빈", "영수"]

project_submit(students, submissions)