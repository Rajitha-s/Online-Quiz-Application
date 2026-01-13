# Online Quiz Application - Python

print("===================================")
print("      ONLINE QUIZ APPLICATION      ")
print("===================================")

name = input("Enter your name: ")
print(f"\nWelcome {name}! Start the quiz.\n")

questions = [
    {
        "question": "1. What is the output of 10 + 20?",
        "options": ["a) 20", "b) 30", "c) 40", "d) 50"],
        "answer": "b"
    },
    {
        "question": "2. Which keyword is used to define a function in Python?",
        "options": ["a) func", "b) define", "c) def", "d) function"],
        "answer": "c"
    },
    {
        "question": "3. Which data type is immutable?",
        "options": ["a) List", "b) Set", "c) Dictionary", "d) Tuple"],
        "answer": "d"
    },
    {
        "question": "4. What does SQL stand for?",
        "options": [
            "a) Structured Query Language",
            "b) Simple Query Language",
            "c) Sequential Query Language",
            "d) None"
        ],
        "answer": "a"
    },
    {
        "question": "5. Which loop runs a fixed number of times?",
        "options": ["a) while", "b) for", "c) do-while", "d) infinite"],
        "answer": "b"
    }
]

score = 0

for q in questions:
    print(q["question"])
    for option in q["options"]:
        print(option)

    user_answer = input("Your answer (a/b/c/d): ").lower()

    if user_answer == q["answer"]:
        print("Correct Answer ✅\n")
        score += 1
    else:
        print(f"Wrong Answer ❌ Correct is '{q['answer']}'\n")

total = len(questions)
percentage = (score / total) * 100

print("========== RESULT ==========")
print("Name       :", name)
print("Score      :", score, "/", total)
print("Percentage :", percentage, "%")

if percentage >= 60:
    print("Result     : PASS 🎉")
else:
    print("Result     : FAIL ❌")
