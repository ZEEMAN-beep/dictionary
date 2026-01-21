akan_dictionary = {
    "hello": "akwaaba",
    "goodbye": "nante yie",
    "thank you": "medaase",
    "please": "mepa wo kyew",
    "yes": "aane",
    "no": "daabi",
    "man": "barima",
    "woman": "baa",
    "child": "abofra",
    "food": "aduan",
    "water": "nsuo",
    "house": "efie",
    "school": "sukuu",
    "friend": "adamfo",
    "love": "odo",
    "money": "sika",
    "work": "adwumadi",
    "day": "da",
    "night": "anadwo",
    "book": "nwoma"
}

languages = {"akan":akan_dictionary}

print("Available languages:")
for language is languages:
    print("-", language.capitalize())

chosen_language = input("choose a language:").lower()

if chosen_language in languages:
    word = input("Enter an English word:").lower()

    dictionary = languages[chosen_language]

    if word in dictionary:
        print("Translate:",dictionary[word])
    else:
         print("word not found in the dictionary.")
else:
         print("Language not available")       