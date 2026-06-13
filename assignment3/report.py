import sys


def read_input_data():
    input = sys.stdin.read().splitlines()
    number = int(input[0])
    student_db = []
    grade_records = []
    for i in range(1, number + 1):
        student_id, student_name = input[i].split(',')
        student_db.append({"student id": student_id, "student name": student_name})

    grade_index = number + 2
    number_grade = int(input[number + 1])
    for i in range(grade_index, grade_index + number_grade):
        student_id, subject, score = input[i].split(',')
        grade_records.append({"student id": student_id, "subject": subject, "score": float(score)})

    return student_db, grade_records


def calculate_subject_metrics(grade_records):
    subject_stats = {}
    for record in grade_records:
        if record['subject'] not in subject_stats:
            subject_stats[record['subject']] = []
        subject_stats[record['subject']].append(record['score'])

    result = {}
    for subject, scores in subject_stats.items():
        average = sum(scores) / len(scores)
        max_score = max(scores)
        min_score = min(scores)
        pass_rate = len([score for score in scores if score >= 60]) / len(scores)
        result[subject] = {'avg': round(average, 1), 'max': round(max_score, 1), 'min': round(min_score, 1), 'pass_rate': f"{round(pass_rate * 100, 1)}%"}

    return result


def calculate_student_total_scores(student_db, grade_records):
    student_scores = []
    for student in student_db:
        student_id = student['student id']
        student_name = student['student name']
        total_score = 0.0
        for record in grade_records:
            if record['student id'] == student_id:
                total_score += record['score']
        student_scores.append({"id": student_id, "name": student_name, "total_score": round(total_score, 1)})

    for i in range(len(student_scores)):
        for j in range(i + 1, len(student_scores)):
            if student_scores[i]["total_score"] < student_scores[j]["total_score"]:
                student_scores[i], student_scores[j] = student_scores[j], student_scores[i]

    return student_scores


def generate_formatted_report(student_db, grade_records, subject_stats, student_scores):
    total_score = 0
    for record in grade_records:
        total_score += record['score']
    total_students = len(student_db)
    total_subjects = len(subject_stats)
    average_score = round(total_score / len(grade_records), 1)

    print(f"Total Students: {total_students}")
    print(f"Total Subject: {total_subjects}")
    print(f"Average Score: {average_score}")
    print()
    print("Subject Analysis:")
    for subject in sorted(subject_stats.keys()):
        stats = subject_stats[subject]
        print(f"{subject.ljust(10)}: Avg: {stats['avg']}, Max: {stats['max']}, Min: {stats['min']}, Pass Rate: {stats['pass_rate']}")
    print()
    print("Student Top-3 Rankings:")
    print(f"{'Student ID'.ljust(13)}{'Student Name'.ljust(15)}{'Total Score'}")
    for student in student_scores[:3]:
        print(f"{student['id'].ljust(13)}{student['name'].ljust(15)}{student['total_score']}")


def main():
    student_db, grade_records = read_input_data()
    subject_stats = calculate_subject_metrics(grade_records)
    student_scores = calculate_student_total_scores(student_db, grade_records)
    generate_formatted_report(student_db, grade_records, subject_stats, student_scores)


main()
