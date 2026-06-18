# taking total amount as imput from user
amount = int(input("please enter the amount for withdraw :"))
# calculating the number of notes of diffrent denominations
note_1 = amount//100
note_2 = (amount%100)//50
note_3 = ((amount%100)%50)//10

print("notes 100 rupee" , note_1)
print("notes 50 rupee" , note_2)
print("notes 10 rupee" , note_3)