qna = {
    "What is the capital of Phillipines?" : "Manila",
    "What is the deepest trench in the world?" : "Mariana Trench",
    "What is the meaning of 'ily?'" : "Iloveyou",
    "This is where you store the value of a certain data type?" : "Variable"
}

score = 0
for question, correct_answer in qna.items():
    user_answer = input(question + " ")
    if user_answer.strip().lower() == correct_answer.lower():
        print("You are correct.")
        score += 1
    else:
        print("Wrong answer! Correct answer is: ", correct_answer)
print("Your score: ", score, "/" ,len(qna))
