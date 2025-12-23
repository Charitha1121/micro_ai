from database import cursor

def get_weak_questions():
    cursor.execute("""
    SELECT question_id FROM progress
    WHERE wrong_count > correct_count
    ORDER BY wrong_count DESC
    """)
    return [row[0] for row in cursor.fetchall()]
