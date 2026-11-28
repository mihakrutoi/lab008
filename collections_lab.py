def word_counts(text):
    text2 = text.lower().split()
    text3 = []
    for word in text2:
        text3.append(str(word).strip(".,!?;:"))
    words_counted = {}
    for word in text3:
        if str(word) in words_counted:
            words_counted[f"{word}"] += 1
        else: 
            words_counted[f"{word}"] = 1
    return words_counted

def word_counts_in_order(dictionary):
    return dict(sorted(dictionary.items()))


def all_topics(first, second):
    first_set = set(first)
    second_set = set(second)
    return sorted(list(first_set | second_set))

def common_topics(first, second):
    first_set = set(first)
    second_set = set(second)
    return sorted(list(first_set & second_set))

dictionary = {"title": "Ужастик", "hours": "5"}
dictionary["hours"] = "7"
dictionary["completed"] = "False"

tuple = (dictionary["title"], dictionary["hours"])
title, hours = tuple

print(dictionary)
print(tuple)
print(title, hours)

# Вариант 12

records = [
    {"title": "A", "category": "скрипка", "amount": 180},
    {"title": "B", "category": "пиано", "amount": 120},
    {"title": "C", "category": "скрипка", "amount": 90},
    {"title": "D", "category": "гитара", "amount": 450},
    {"title": "E", "category": "пиано", "amount": 210},
    {"title": "F", "category": "скрипка", "amount": 80}
]

def totals_by_category(records):
    totals = {}
    for diction in records:
        if diction["category"] not in totals:
            name = diction["category"]
            totals[f"{name}"] = 0
        if diction["category"] in totals:
            name = diction["category"]
            totals[f"{name}"] += diction["amount"]
    return totals

print(totals_by_category(records))

def titles_in_category(records, category):
    titles = []
    for diction in records:
        if diction["category"] == category:
            titles.append(diction["title"])
    return titles

print(titles_in_category(records, "скрипка"))
