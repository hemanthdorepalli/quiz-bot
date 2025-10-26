
from .constants import BOT_WELCOME_MESSAGE, PYTHON_QUESTION_LIST


def generate_bot_responses(message, session):
    bot_responses = []

    current_question_id = session.get("current_question_id")
    if not current_question_id:
        bot_responses.append(BOT_WELCOME_MESSAGE)

    success, error = record_current_answer(message, current_question_id, session)

    if not success:
        return [error]

    next_question, next_question_id = get_next_question(current_question_id)

    if next_question:
        bot_responses.append(next_question)
    else:
        final_response = generate_final_response(session)
        bot_responses.append(final_response)

    session["current_question_id"] = next_question_id
    session.save()

    return bot_responses


def record_current_answer(answer, current_question_id, session):
    """
    Validates and stores the answer for the current question in the Django session.
    """
    if current_question_id is None:
        return True, ""

    user_answers = session.get("user_answers", {})
    user_answers[current_question_id] = answer
    session["user_answers"] = user_answers
    return True, ""



def get_next_question(current_question_id):
    """
    Returns the next question and its id (index) from PYTHON_QUESTION_LIST.
    """
    next_index = 0 if current_question_id is None else current_question_id + 1

    if next_index < len(PYTHON_QUESTION_LIST):
        question_data = PYTHON_QUESTION_LIST[next_index]
        question_text = question_data["question_text"] + "\nOptions: " + ", ".join(question_data["options"])
        return question_text, next_index
    else:
        return None, None



def generate_final_response(session):
    """
    Calculates the user's score and generates the final result message.
    """
    user_answers = session.get("user_answers", {})
    total_questions = len(PYTHON_QUESTION_LIST)
    correct_count = 0

    # Count correct answers
    for idx, question_data in enumerate(PYTHON_QUESTION_LIST):
        correct_answer = question_data["answer"]
        user_answer = user_answers.get(idx)
        if user_answer == correct_answer:
            correct_count += 1

    score_percentage = (correct_count / total_questions) * 100

    # Generate final message
    final_message = (
        f"Quiz Completed!\n"
        f"Your score: {correct_count}/{total_questions} ({score_percentage:.2f}%)\n"
    )


    if score_percentage == 100:
        final_message += "Excellent! You got all questions right. 🎉"
    elif score_percentage >= 70:
        final_message += "Good job! Keep practicing to get even better. 👍"
    elif score_percentage >= 50:
        final_message += "Not bad, but you should review some concepts. 🤔"
    else:
        final_message += "You need more practice. Don't give up! 💪"

    return final_message

