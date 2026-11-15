import tkinter as tk

# مسابقة قصيرة في مادة لغتي للصف الثالث الابتدائي
questions = [
    {
        "question": "أي كلمة تدل على اسم؟",
        "answers": ["يكتب", "مدرسة", "إلى"],
        "correct": "مدرسة",
    },
    {
        "question": "أي كلمة تدل على فعل؟",
        "answers": ["يلعب", "حديقة", "من"],
        "correct": "يلعب",
    },
    {
        "question": "أي كلمة تدل على حرف؟",
        "answers": ["كتاب", "يقرأ", "في"],
        "correct": "في",
    },
]

root = tk.Tk()
root.title("مسابقة لغتي الممتعة")
root.geometry("700x520")
root.configure(bg="#FFF4F7")
root.resizable(False, False)

question_number = 0
score = 0
answered = False

# عنوان المسابقة
title = tk.Label(
    root,
    text="🌸 مسابقة لغتي الممتعة 🌸",
    font=("Arial", 25, "bold"),
    bg="#FFF4F7",
    fg="#A83E69",
)
title.pack(pady=(28, 8))

subtitle = tk.Label(
    root,
    text="اختاري الإجابة الصحيحة واجمعي النجوم!",
    font=("Arial", 16),
    bg="#FFF4F7",
    fg="#654657",
)
subtitle.pack(pady=(0, 18))

score_label = tk.Label(
    root,
    text="النجوم: ٠",
    font=("Arial", 16, "bold"),
    bg="#FFE1EB",
    fg="#8B3157",
    padx=18,
    pady=8,
)
score_label.pack(pady=6)

question_label = tk.Label(
    root,
    text="",
    font=("Arial", 22, "bold"),
    bg="#FFFFFF",
    fg="#493444",
    width=34,
    height=3,
    wraplength=560,
)
question_label.pack(pady=18)

feedback_label = tk.Label(
    root,
    text="",
    font=("Arial", 16, "bold"),
    bg="#FFF4F7",
    fg="#39745B",
)
feedback_label.pack(pady=6)

answer_buttons = []


def show_question():
    """اعرض السؤال الحالي والاختيارات الثلاثة."""
    global answered
    answered = False
    feedback_label.config(text="")
    question_label.config(text=questions[question_number]["question"])

    for index, button in enumerate(answer_buttons):
        answer = questions[question_number]["answers"][index]
        button.config(text=answer, state="normal", bg="#E7DDF8", fg="#493444")

    next_button.config(text="السؤال التالي ←", state="disabled")


def check_answer(answer, button):
    """تحقق من إجابة الطالبة وسجل النقطة."""
    global score, answered
    if answered:
        return

    answered = True
    correct_answer = questions[question_number]["correct"]

    if answer == correct_answer:
        score = score + 1
        score_label.config(text=f"النجوم: {score} ⭐")
        feedback_label.config(text="إجابة صحيحة! أحسنتِ 👏", fg="#28744D")
        button.config(bg="#BFE8CC")
    else:
        feedback_label.config(text=f"قريبة! الإجابة الصحيحة: {correct_answer} 🌷", fg="#A83E69")
        button.config(bg="#F7D4DF")

    for other_button in answer_buttons:
        other_button.config(state="disabled")

    next_button.config(state="normal")
    if question_number == len(questions) - 1:
        next_button.config(text="شاهدي النتيجة ✨")


def next_question():
    """انتقل للسؤال التالي أو اعرض النتيجة النهائية."""
    global question_number
    if question_number < len(questions) - 1:
        question_number = question_number + 1
        show_question()
    else:
        show_result()


def show_result():
    question_label.config(text=f"نتيجتك: {score} من {len(questions)} نجوم!")
    for button in answer_buttons:
        button.pack_forget()
    feedback_label.config(text="بطلة لغتي! استمري بالتعلّم 🌟", fg="#28744D")
    next_button.config(text="العبِي مرة ثانية", state="normal", command=restart_game)


def restart_game():
    """ابدأ المسابقة من جديد."""
    global question_number, score
    question_number = 0
    score = 0
    score_label.config(text="النجوم: ٠")
    for button in answer_buttons:
        button.pack(pady=7, ipadx=20, ipady=8)
    next_button.config(command=next_question)
    show_question()


# أزرار الإجابات
button_colors = ["#E7DDF8", "#FFE2B8", "#D4F0E5"]
for index in range(3):
    button = tk.Button(
        root,
        text="",
        font=("Arial", 18, "bold"),
        width=24,
        relief="flat",
        cursor="hand2",
        command=lambda i=index: check_answer(
            questions[question_number]["answers"][i], answer_buttons[i]
        ),
    )
    button.config(bg=button_colors[index], fg="#493444", activebackground="#FFD2E1")
    button.pack(pady=7, ipadx=20, ipady=8)
    answer_buttons.append(button)

next_button = tk.Button(
    root,
    text="السؤال التالي ←",
    font=("Arial", 15, "bold"),
    bg="#D85C89",
    fg="white",
    activebackground="#B94370",
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    state="disabled",
    command=next_question,
)
next_button.pack(pady=14, ipadx=18, ipady=7)

show_question()
root.mainloop()
