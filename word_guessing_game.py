import random

easy_level = [
    'pant', 'plant', 'orange', 'cat', 'dog',
    'eat', 'tiger', 'train', 'book', 'apple',
    'fish', 'tree', 'chair', 'water', 'house'
]

medium_level = [
    'elephant', 'computer', 'mountain', 'diamond',
    'bicycle', 'hospital', 'umbrella', 'calendar',
    'adventure', 'dinosaur', 'butterfly', 'keyboard',
    'football', 'chocolate', 'rainbow'
]

hard_level = [

    'extraordinary', 'architecture', 'philosophy',
    'psychology', 'astronomy', 'consequence',
    'environment', 'intelligence', 'communication',
    'responsibility', 'entrepreneur', 'investigation',
    'phenomenon', 'civilization', 'encyclopedia'
]

print("Wellcome to word gussing game !!")


level = input("Please Enter  level you want play. easy , medium, hard !: ").lower();
print('If you want quit and how the word press 0 ')
if(level =="easy"):
  secreat = random.choice(easy_level)
elif(level =="medium"):
  secreat = random.choice(medium_level)
elif(level =="hard"):
  secreat = random.choice(hard_level)
else:
  print("Invalid level so defult is easy level.")
  secreat = random.choice(easy_level)
  
  
score = 0;
print('\nThe secreat word length is : ' , len(secreat))

while True:
  guess = input("Enter your guess word !!")
  if(guess == "0"):
    print(f'The word is : {secreat}' )
    break
  score += 1
  if(guess == secreat):
    print(f"Congralution you guessed the word in {score} score . Word is {secreat}")
    break
  
  hint = ""
  for i in range(len(secreat)):
    if( i < len(guess) and guess[i] == secreat[i]):
      hint += guess[i]
    else:
      hint += "_"
  print(hint)
