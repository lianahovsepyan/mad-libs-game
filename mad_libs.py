import random

def get_input(prompt):
    return input(prompt + ": ")

def story_hospital():
    num1 = get_input("Enter a number")
    time_measure = get_input("Enter a measure of time (e.g. days, years)")
    transport = get_input("Enter a mode of transportation")
    adj1 = get_input("Enter an adjective")
    adj2 = get_input("Enter another adjective")
    noun1 = get_input("Enter a noun")
    color = get_input("Enter a color")
    body_part1 = get_input("Enter a part of the body")
    verb1 = get_input("Enter a verb")
    num2 = get_input("Enter a second number")
    noun2 = get_input("Enter a second noun")
    noun3 = get_input("Enter a third noun")
    body_part2 = get_input("Enter a second part of the body")
    verb2 = get_input("Enter a second verb")
    noun4 = get_input("Enter a fourth noun")
    adj3 = get_input("Enter a third adjective")
    silly = get_input("Enter a silly word")

    story = f"\nIt was about {num1} {time_measure} ago when I arrived at the hospital in a {transport}. " \
            f"The hospital is a/an {adj1} place, there are a lot of {adj2} {noun1} here. " \
            f"There are nurses here who have {color} {body_part1}. If someone wants to come into my room I told them that they have to {verb1} first. " \
            f"I’ve decorated my room with {num2} {noun2}. Today I talked to a doctor and they were wearing a {noun3} on their {body_part2}. " \
            f"I heard that all doctors {verb2} {noun4} every day for breakfast. The most {adj3} thing about being in the hospital is the {silly} {noun1}!"
    print(story)

def story_camping():
    name = get_input("Enter a person's name")
    noun1 = get_input("Enter a noun")
    adj_feeling1 = get_input("Enter a feeling/adjective")
    verb1 = get_input("Enter a verb")
    adj_feeling2 = get_input("Enter another feeling/adjective")
    animal1 = get_input("Enter an animal")
    verb2 = get_input("Enter another verb")
    color1 = get_input("Enter a color")
    verb_ing = get_input("Enter a verb ending in 'ing'")
    adverb = get_input("Enter an adverb ending in 'ly'")
    num1 = get_input("Enter a number")
    time_measure = get_input("Enter a measure of time")
    color2 = get_input("Enter another color")
    animal2 = get_input("Enter another animal")
    num2 = get_input("Enter another number")
    silly = get_input("Enter a silly word")
    noun2 = get_input("Enter another noun")

    story = f"\nThis weekend I am going camping with {name}. I packed my lantern, sleeping bag, and {noun1}. " \
            f"I am so {adj_feeling1} to {verb1} in a tent. I am {adj_feeling2} we might see a(n) {animal1}, I hear they’re kind of dangerous. " \
            f"While we’re camping, we are going to hike, fish, and {verb2}. I have heard that the {color1} lake is great for {verb_ing}. " \
            f"Then we will {adverb} hike through the forest for {num1} {time_measure}. If I see a {color2} {animal2} while hiking, I am going to bring it home as a pet! " \
            f"At night we will tell {num2} {silly} stories and roast {noun2} around the campfire!!"
    print(story)

def story_castle():
    name = get_input("Enter a person's name")
    adj1 = get_input("Enter an adjective")
    color = get_input("Enter a color")
    animal = get_input("Enter an animal")
    place = get_input("Enter a place")
    adj2 = get_input("Enter a second adjective")
    creatures1 = get_input("Enter magical creatures (plural)")
    adj3 = get_input("Enter a third adjective")
    creatures2 = get_input("Enter magical creatures 2 (plural)")
    room = get_input("Enter a room in a house")
    noun1 = get_input("Enter a noun")
    noun2 = get_input("Enter a second noun")
    plural_noun3 = get_input("Enter a plural noun")
    adj4 = get_input("Enter a fourth adjective")
    plural_noun4 = get_input("Enter another plural noun")
    num = get_input("Enter a number")
    time_measure = get_input("Enter a measure of time")
    verb_ing = get_input("Enter a verb ending in 'ing'")
    adj5 = get_input("Enter a fifth adjective")
    noun5 = get_input("Enter a fifth noun")

    story = f"\nDear {name}, I am writing to you from a {adj1} castle in an enchanted forest. " \
            f"I found myself here one day after going for a ride on a {color} {animal} in {place}. " \
            f"There are {adj2} {creatures1} and {adj3} {creatures2} here! In the {room} there is a pool full of {noun1}. " \
            f"I fall asleep each night on a {noun2} of {plural_noun3} and dream of {adj4} {plural_noun4}. " \
            f"It feels as though I have lived here for {num} {time_measure}. I hope one day you can visit, although the only way to get here now is {verb_ing} on a {adj5} {noun5}!!"
    print(story)

def main():
    templates = [story_hospital, story_camping, story_castle]
    
    print("Welcome to Mad Libs Game!")
    print("Choose a template or let us pick randomly for you:")
    print("1. Hospital Story")
    print("2. Camping Story")
    print("3. Enchanted Castle Story")
    print("4. Surprise me! (Random template)")

    choice = input("Enter choices (1-4): ").strip()

    if choice == '1':
        templates[0]()
    elif choice == '2':
        templates[1]()
    elif choice == '3':
        templates[2]()
    elif choice == '4':
        random_story = random.choice(templates)
        random_story()
    else:
        print("Invalid choice! Defaulting to a random story...\n")
        random.choice(templates)()

if __name__ == "__main__":
    main()
