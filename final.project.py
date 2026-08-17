def menu():
    choose = input("select one of the options below!\n"
                   "vocabulary\n"
                   "grammar\n"
                   "about\n.").strip().lower()
    print (f"You have selected {choose}")
    print("Let's begin!")
    if choose == "vocabulary":
        print("Let's begin your vocabulary quiz") 
        vocabulary_quiz() 
    elif choose == "grammar":
        print("Let's begin your grammar quiz ")  
        grammar_quiz()
    elif  choose == "about":
        print("You can see information about the developer")
        about()

def vocabulary(question, answers):
    answer= input(question)
    while answer == "":
        print("This field cannot be empty!")
        answer = input(question)
    if answer.lower () in answers:
        print("correct")
        return 1
    else:
        print("incorrect")
        return 0
def vocabulary_quiz():
    score = 0
    score += vocabulary ("what is the opposite of ' healthy'?",    ["unhealthy"])
    score += vocabulary ("what is the opposite of 'heavy'?",       ["light"])
    score += vocabulary ("what is the opposite of 'beautiful'?",   ["ugly"])
    score += vocabulary ("what is the opposite of 'legal'?",       [ "illegal"])
    score += vocabulary ("what is the opposite of 'tall'?",        ["short"])
    score += vocabulary("what is the opposite of 'big'?",          ["small","little"])
    score += vocabulary ("what is the opposite of 'easy'?",        ["difficult"])
    score += vocabulary ("what is the opposite of 'cold'?",        ["hot","warm"])
    score += vocabulary ("what is the opposite of 'strong'?",      ["weak"])
    score += vocabulary ("what is the opposite of 'lazy'?",        ["hard-working"])
    print(f"your score is {score} out of 10.")
    if score >= 8:
        print("Excellent job!")
    elif 5<= score <= 7 :
        print("Good job!")
    elif 2<= score <=4 :
        print("You need to improve your vocabulary range!")
    elif score <=1:
        print("You need to take English lessons!")

def grammar(question, answers):
    answer = input (question)
    while answer == "":
        print("This field cannot be left empty!")
        answer = input(question)
    if answer.lower () in answers:
        print("Correct")
        return 1
    else:
        print("Incorrect")
        return 0
def grammar_quiz():
    score = 0
    score += grammar("Complete the sentence: I am bored because there is .....to do.", ["nothing"])
    score += grammar ("Complete the sentence: I will go to Germany next year.... I get a visa.", ["if"])
    score += grammar ("Complete the sentence: She said that she....gone to Japan before.", ["had"])
    score += grammar ("What is the Past Participle of the verb 'Drink'?", ["drunk"])
    score += grammar ("Does 'Having a car' mean NOW or BEFORE?", ["now"])
    score += grammar (" Which is correct:' she should go. or she should to go'?", ["she should go"])
    score += grammar ("Complete the sentence: 'she.....a car'.", [ "has"])
    score += grammar ("Negate this verb: 'Do'.", ["don't", "do not"])
    score += grammar ("Which question asks for someone's opinion? 'What is the shop like?, Do you like the shop'?", ["Do you like the shop?"])
    score += grammar ("Complete the sentence: 'I  go to work ....5 o'clock.", ["at"])
    print(f"your score is {score} out of 10.")
    if score >= 8:
        print("Excellent job!")
    elif 5<= score <= 7 :
        print("Good job!")
    elif 2<= score <=4 :
        print("You need to improve your grammar range!")
    elif score <=1:
        print("You need to take English lessons!")

def about():
    print("My name is Armin, I have worked as an English teacher and I decided to create this app to show that I have some prgramming skills.")
menu()
