# two strings containing whitespace and corrected with 2 string method

sentence_1 = "    My name is JiBriN jIBo and i am learning python Programming   "

sentence_2 = "   tHis aSsesSment reQuires mE to DemosTrate how to Clean whitespace and inconsisTence uiSng striNg meThoDs    "

new_sentence = sentence_2.replace("Clean", "fix").strip().title() 

print (f" correction for sentence 1 is: {sentence_1.strip().title()}") 

print (f" correction for sentence 2 is: {sentence_2.strip().title()}")

print (f" correction for sentence 1 using lower method is: {sentence_1.strip().lower()}")

print (f" correction for sentence 2 using lower method is: {sentence_2.strip().lower()}")

print (new_sentence)


