def generate_sql(question: str):
    q = question.lower()

    # count python enrollments 2024
    if "how many students" in q and "python" in q:
        return """
        SELECT COUNT(*) as total
        FROM enrollments e
        JOIN courses c ON e.course_id = c.id
        WHERE c.name LIKE '%python%'
        AND strftime('%Y', e.enrolled_at) = '2024';
        """

    # list students
    if "list students" in q:
        return "SELECT * FROM students;"

    # list courses
    if "list courses" in q:
        return "SELECT * FROM courses;"

    # enrollments count
    if "total enrollments" in q:
        return "SELECT COUNT(*) as total FROM enrollments;"

    return "SELECT 'Query not supported' as message;"