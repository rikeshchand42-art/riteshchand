# user_input = input("Enter a word or sentence: ")
# vowels = set()
# vowel_set = {'a', 'e', 'i', 'o', 'u'}
# for char in user_input.lower():
#     if char in vowel_set:
#         vowels.add(char)
# print("Unique vowels found:", vowels)
# print("Total number of unique vowels:", len(vowels))



# dictionary={}
# unique_words=set()
# user_input=int(input('how many words do you want to add: '))
# for i in range(user_input+1):
#     choice=int(input('press 1. add 2. display 3. remove 4. exit: '))
#     if choice==1:
#         word=input('enter a words: ')
#         if word in unique_words:
#             print(f'{word} already exists')
#         else:
#             meaning=input('enter the meaning that word: ')
#             dictionary[word]=meaning
#             unique_words.add(word)
#     elif choice==2:
#         for i,j in dictionary.items():
#             print(i, ' ' ,j)  
#     elif choice==3:
#         word=input('enter the word to remove: ')
#         if word not in unique_words:
#             print(f'{word} does not exist')
#         else:
#             dictionary.pop(word)
#             unique_words.remove(word)
#     else:
#         break
#     print(unique_words) 
  


# import random

# quiz_questions = {
#     "Q1": {
#         "question": "What is the capital of Nepal?",
#         "options": {
#             "A": "Bhaktapur",
#             "B": "Dharan",
#             "C": "Kathmandu",
#             "D": "Dang"
#         },
#         "answer": "C"
#     },
#     "Q2": {
#         "question": "Which data type is used to store key-value pairs in Python?",
#         "options": {
#             "A": "List",
#             "B": "Tuple",
#             "C": "Set",
#             "D": "Dictionary"
#         },
#         "answer": "D"
#     },
#     "Q3": {
#         "question": "Which keyword is used to define a function in Python?",
#         "options": {
#             "A": "func",
#             "B": "define",
#             "C": "def",
#             "D": "function"
#         },
#         "answer": "C"
#     }
# }
# question_keys = list(quiz_questions.keys())
# random.shuffle(question_keys)

# score = 0
# for key in question_keys:
#     print("\n" + quiz_questions[key]["question"])

#     for option, text in quiz_questions[key]["options"].items():
#         print(f"{option}. {text}") 

#     user_answer = input("Enter your answer (A, B, C, or D): ").upper()

#     if user_answer == quiz_questions[key]["answer"]:
#         print("Correct!")
#         score += 1
#     else:
#         print("Wrong!")
#         print("Correct answer is:", quiz_questions[key]["answer"])

# print("\nQuiz Completed!")
# print("Your final score:", score, "out of", len(quiz_questions))




# num_items = int(input("Enter the total number of items purchased: "))
# prices = []
# for i in range(1, num_items + 1):
#     price = float(input(f"Enter price of item {i}: "))
#     prices.append(price)
# total_cost = sum(prices)
# print("Total cost of items:", total_cost)



# sentence = input("Enter a sentence: ")
# words = sentence.split()
# total_word_count = len(words)
# unique_words = set()
# for word in words:
#     unique_words.add(word.lower())
# print("Total number of words:", total_word_count)
# print("Number of unique words:", len(unique_words))





# sentence = input("Enter a sentence: ")
# words = sentence.split()
# word_count = {}
# for word in words:
#     word = word.lower()
#     word_count[word] = word_count.get(word, 0) + 1
# for word in sorted(word_count):
#     print(f"{word}: {word_count[word]}")




