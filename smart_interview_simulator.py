import tkinter as tk
from tkinter import messagebox
import datetime

questions = [
    {
        "question": "What is Python?",
        "keywords": ["programming", "language", "python"]
    },
    {
        "question": "What is OOP?",
        "keywords": ["object", "class", "inheritance", "polymorphism"]
    },
    {
        "question": "What is Machine Learning?",
        "keywords": ["data", "algorithm", "learning", "model"]
    },
    {
        "question": "What is a Database?",
        "keywords": ["data", "table", "storage"]
    },
    {
        "question": "What are your strengths?",
        "keywords": []
    }
]

current_question = 0
score = 0

def start_interview():
    global candidate_name
    candidate_name = name_entry.get()

    if candidate_name == "":
        messagebox.showwarning("Warning", "Enter your name!")
        return

    name_frame.pack_forget()
    interview_frame.pack()
    show_question()

def show_question():
    question_label.config(
        text=f"Question {current_question + 1}: {questions[current_question]['question']}"
    )
    answer_entry.delete(0, tk.END)

def submit_answer():
    global current_question, score

    answer = answer_entry.get().lower()
    keywords = questions[current_question]["keywords"]

    if keywords:
        matches = sum(1 for word in keywords if word in answer)

        if matches >= len(keywords) // 2:
            score += 1
    else:
        if len(answer) > 10:
            score += 1

    current_question += 1

    if current_question < len(questions):
        show_question()
    else:
        show_result()

def show_result():
    interview_frame.pack_forget()

    percentage = (score / len(questions)) * 100

    if percentage >= 80:
        result = "Excellent"
    elif percentage >= 60:
        result = "Good"
    else:
        result = "Needs Improvement"

    result_text = (
        f"Candidate: {candidate_name}\n"
        f"Score: {score}/{len(questions)}\n"
        f"Percentage: {percentage:.2f}%\n"
        f"Performance: {result}"
    )

    result_label.config(text=result_text)
    result_frame.pack()

    with open("interview_results.txt", "a") as file:
        file.write(
            f"{datetime.datetime.now()} | "
            f"{candidate_name} | "
            f"Score: {score}/{len(questions)} | "
            f"{result}\n"
        )

root = tk.Tk()
root.title("Smart Interview Simulator")
root.geometry("600x400")

# Name Frame
name_frame = tk.Frame(root)

tk.Label(
    name_frame,
    text="SMART INTERVIEW SIMULATOR",
    font=("Arial", 16, "bold")
).pack(pady=20)

tk.Label(name_frame, text="Enter Your Name:").pack()

name_entry = tk.Entry(name_frame, width=30)
name_entry.pack(pady=10)

tk.Button(
    name_frame,
    text="Start Interview",
    command=start_interview
).pack()

name_frame.pack()

# Interview Frame
interview_frame = tk.Frame(root)

question_label = tk.Label(
    interview_frame,
    text="",
    wraplength=500,
    font=("Arial", 12)
)
question_label.pack(pady=20)

answer_entry = tk.Entry(interview_frame, width=50)
answer_entry.pack(pady=10)

tk.Button(
    interview_frame,
    text="Submit Answer",
    command=submit_answer
).pack()

# Result Frame
result_frame = tk.Frame(root)

result_label = tk.Label(
    result_frame,
    text="",
    font=("Arial", 12),
    justify="left"
)
result_label.pack(pady=20)

tk.Button(
    result_frame,
    text="Exit",
    command=root.destroy
).pack()

root.mainloop()