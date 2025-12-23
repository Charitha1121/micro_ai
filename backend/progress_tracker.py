from database import cursor, conn

def update_progress(question_id, chunk_id, is_correct):
    cursor.execute(
        "SELECT correct_count, wrong_count FROM progress WHERE question_id=?",
        (question_id,)
    )
    row = cursor.fetchone()

    if row:
        correct, wrong = row
        if is_correct:
            correct += 1
        else:
            wrong += 1

        cursor.execute(
            "UPDATE progress SET correct_count=?, wrong_count=? WHERE question_id=?",
            (correct, wrong, question_id)
        )
    else:
        cursor.execute(
            "INSERT INTO progress VALUES (?, ?, ?, ?)",
            (question_id, chunk_id, 1 if is_correct else 0, 0 if is_correct else 1)
        )

    conn.commit()
