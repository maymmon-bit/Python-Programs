# import random

# Array of words
# words = ["antelope", "ape", "badger", "bear", "beaver", "bison", "crocodile", "elephant",
#          "elk", "ferret", "goat", "goose", "kangaroo", "llama", "lion", "monkey", "moose",
#          "orangutan", "shark", "snake", "tiger", "whale", "wombat"]

# random_no=random.randint(0,len(words)-1)
# print(words[random_no])
# secrete=words[random_no]
# attempt=len(secrete)+3
# print(attempt)
# count=1
# print("Hint: ",len(secrete))
# correct=[]
# incorrect=[]
# while(count<=attempt):
#     guess_name=input("Enter your guess animal: ").lower()
    
#     while len(secrete)!=len(guess_name):
#          guess_name=input("Enter your guess animal again: ").lower()

#     if secrete==guess_name:
#         print("Congrat!! Winner.")
#         print("Attempt : ",count)
#         break
#     else:
#         print("Sorry! You Lose.")

#         for i in guess_name:
#             if i in secrete:
#                 if i not in correct:
#                     correct.append(i)
#             else:
#                 if i not in incorrect:
#                     incorrect.append(i)
#         print("Correct letter: ",correct)
#         print("Incorrect letter: ",incorrect)

#     count+=1

questions = [1, 2, 3, 4, 5, 6, 7, 8, 9]
countries = ["England", "France", "Spain", "Italy", "Germany", "Scotland", "Wales", "United Arab Emirates", "China"]
capitals = ["London", "Paris", "Madrid", "Rome", "Berlin", "Edinburgh", "Cardiff", "Abu Dhabi", "Beijing"]

user_name = input("Enter player name: ")
count = 1
score=0
done_que=[]
while (count<=5):
    no=int(input("Enter no between 1 to 9: "))

    while no<=0 or no>len(questions) or no in done_que:
        no=int(input("Enter no between 1 to 9: "))
   
    done_que.append(no)
    no=no-1
    print(done_que)
    print("What is the capital of ",countries[no],"?")
    ans = input("Capital : ").lower()
    if ans==capitals[no].lower():
        score+=1
    else:
        print("Inorrect!Captital is: ",capitals[no])
    count+=1
print(user_name)
print("The Score : ",score)

