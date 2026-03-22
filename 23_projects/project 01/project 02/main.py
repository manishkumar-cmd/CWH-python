questions=[
  ["What is the capital of France?", "Berlin", "Madrid", "Paris", "Rome", 2],
  ["Who wrote 'Hamlet'?", "Charles Dickens", "William Shakespeare", "Mark Twain", "Leo Tolstoy", 1],
  ["Which planet is known as the Red Planet?", "Earth", "Mars", "Jupiter", "Venus", 1],
  ["What is the largest ocean on Earth?", "Atlantic Ocean", "Indian Ocean", "Pacific Ocean", "Arctic Ocean", 2],
  ["Who is known as the Father of the Nation in India?", "Jawaharlal Nehru", "Subhas Chandra Bose", "Mahatma Gandhi", "Bhagat Singh", 2],
  ["Which gas do plants absorb from the atmosphere?", "Oxygen", "Nitrogen", "Carbon Dioxide", "Hydrogen", 2],
  ["What is the currency of Japan?", "Yuan", "Won", "Yen", "Dollar", 2],
  ["Who discovered gravity?", "Albert Einstein", "Isaac Newton", "Galileo Galilei", "Nikola Tesla", 1],
  ["Which is the smallest continent?", "Asia", "Australia", "Europe", "Antarctica", 1],
  ["What is the boiling point of water at sea level?", "90°C", "80°C", "100°C", "120°C", 2]
]
prices=[1000,2000,3000,4000,5000,6000,7000,8000,9000,10000]
i=0

for question in questions:

    print(question[0])
    print(f"a.{question[1]}")
    print(f"b.{question[2]}")
    print(f"c.{question[3]}")
    print(f"d.{question[4]}")
    a=int(input("Enter your answer: "))
    if a==question[5]:
        print("Correct")
    else:
        print("Incorrect")
        break
    # sum+=prices[i]
    print(f"You won {prices[i]}")
    i+=1
        # print(f"The correct answer is {question[5]}")    print("\n")