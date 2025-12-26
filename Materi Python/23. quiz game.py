questions = (
    "How many elements are in the periodic table?: ",
    "Which animal lays the largest eggs?: ",
    "How many bones are in the human body?: ",
    "Which planet in the solar system is the hottest?: "
)

options = (
    ("A. 116", "B. 117", "C. 118", "D. 119"),
    ("A. whale", "B. crocodile", "C. elephant", "D. ostrich"),
    ("A. 206", "B. 207", "C. 208", "D. 209"),
    ("A. mercury", "B. venus", "C. earth", "D. mars")
)

answers = ("C.", "D.", "A.", "B.")  # Jawaban benar dengan titik biar konsisten

guesses = []
score = 0

print("QUIZ GAME\n")

for index, question in enumerate(questions, start=1):
    print(f"{index}. {question}")
    for option in options[index - 1]:
        print(f"   {option}")

    # Input jawaban langsung di bawah soal
    guess = input(f"Enter your answer (A, B, C, D): ").upper()
    guesses.append(guess)

    # Cek langsung benar/salah
    correct_answer = answers[index - 1]
    if guess + "." == correct_answer:
        print("CORRECT!\n")
        score += 1
    else:
        print(f"INCORRECT! Correct answer: {correct_answer}\n")

# Tampilkan hasil akhir
print("----------------------------")
print(f"You got {score}/{len(questions)} correct!")
