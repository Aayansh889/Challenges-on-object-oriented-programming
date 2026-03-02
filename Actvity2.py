class flashcard:
    def __init__(self,word,meaning):
        self.word=word
        self.meaning=meaning
    def __str__(self):
        return self.word + '('+self.meaning+')'
flash=[]
print("Welcome to flashcard application")
while(True):
    word=input("Enter the word you want to add to the flashcard:")
    meaning=input("Enter the meaning of the word:")
    flash.append(flashcard(word,meaning))
    option=int(input("Enter 0 if you want to enter another flashcard otherwise enter 1:"))
    if option==1:
        break
print("Your flashcards")
for i in flash:
    print(">",i)
print("The word inside the bracket is the meaning and the word outside is the word you entered")