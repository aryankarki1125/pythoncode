message = input(" > ")
converted = message.split(" ")
emoji = {
    "happy": "😊",
    "sad" : "😢",
    "cry": "😭"
}
output = ""
for word in converted:
    output += emoji.get(word,word)
print(output)