# FILE HEADER
# ----------------------------------------------------------
# ITSS 3311 - Assignment 4: Student Grade Book Lookup
# Student Name: Alexi Chung
# Date: September 21, 2026
# File: grade_book_lookup.py
#
# Description:
# Look up a student in a grade book dictionary. If found,
# reports stats. If not found, offers to add the student.
# Uses: dictionaries, lists, sum(), len(), max(), sorted()
# ----------------------------------------------------------

gradebook = {
    "Maria": [97, 92, 89],
    "Sarah": [90, 87, 75],
    "Ryan": [92, 91, 78],
}

name = input("Enter a name to look up:")
# This was surprisingly what I was struggling with the most. 
# I was just so used to assoicating gradebook with scores, so I didn't 
# think to write out "name = input("Enter a name to look up:")"

if name in gradebook:
    scores = gradebook[name]
    average = sum(scores) / len(scores)
    print(f"{name} : {gradebook[name]}")
    print(f"Average: {sum(scores) / len(scores)}")
    print(f"Highest: {max(scores)}")
    above_count = 0
    for score in scores:
        if score > average:
            above_count += 1
    print(f"Scores Above Average: {above_count}")
    sorted_scores = sorted(scores, reverse=True)
    print(f"Scores Sorted (Highest to Lowest): {sorted_scores}")
# For some reason, the program wouldn't run correctly without the "reverse=True" when I wanted to
# sort the scores from highest to lowest. So when I was trying to match the instructions, this really 
# tripped me up

else:
    print(f"{name} is not in gradebook, would you like to add them? (y/n)")
    choice = input(). strip().upper()

    if choice.upper() == "Yes" or choice.upper() == "Y" or choice.lower() == "yes" or choice.lower() == "y":
        print("Enter the scores for the new student, separated by commas:")
        raw_scores = input()
# I put a bunch of different ways to say yes, because I kept on answering yes in different ways, and not
# everyone would say yes in the same way.

    scores = [int(x.strip()) for x in raw_scores.split(",")]
    gradebook[name] = scores


    print(name, "added!")
    scores = gradebook[name]
    average = sum(scores) / len(scores)
    print(f"{name} : {gradebook[name]}")
    print(f"Average: {sum(scores) / len(scores)}")
    print(f"Highest: {max(scores)}")
    above_count = 0
    for score in scores:
        if score > average:
                above_count += 1

    print(f"Scores Above Average: {above_count}")

    sorted_scores = sorted(scores, reverse=True)
    print(f"Scores Sorted (Highest to Lowest): {sorted_scores}")

# print(name, scores, average, highest, above_count, sorted_scores)