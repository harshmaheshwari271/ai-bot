# Greet the user 
print("Hello! I am AI Bot. What's your name? : ")

# Get user input 
name=input()

# Respond to the user's name 
print(f"Nice to meet you, {name}!") 

#Ask a question 
print("How are you felling today? (good?bad) : ")
mood=input().lower()

#Use condingal statements to respond based on input 
if mood == "good" or  mood=="nice":
    print("I'm glad to hear that!")
elif mood == "bad":
    print("I'm sorry to hear that.Hope thigs get better soon.")
else:
    print("I see.sometimes it's hard to  put feelings into words.") 

# End the conversation 
print(f"It was nice chating with you {name}. Goodbye!")
