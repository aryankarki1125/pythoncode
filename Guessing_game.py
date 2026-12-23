guess_count=1
Secret_num=9
guess_limit=3
print("Guess the correct number in three tries.")
while guess_count<=guess_limit:
    guess = int(input('Guess: '))
    guess_count=guess_count+1
    if guess==Secret_num:
        print('You won!')
        break
else:
    print('Sorry you failed!')