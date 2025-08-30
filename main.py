meme_dict = {
            "CRINGE": "Something weird or shamefull",
            "LOL": "something very funny",
            "AURA": "You did something cool, or respectfull",
            "BUM": "Lazy person",
            "SLAY": "Youre very cool"
            }
word = input("Enter word that you don't know(with upper case letters!!): ")
if word in meme_dict.keys():
    print(meme_dict[word])
else:
    print("Sorry, the word is not found:(")
