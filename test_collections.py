from collections_lab import word_counts, word_counts_in_order, all_topics, common_topics, totals_by_category, titles_in_category

records = [
    {"title": "A", "category": "основное", "amount": 4},
    {"title": "B", "category": "дополнительное", "amount": 2},
    {"title": "C", "category": "основное", "amount": 3},
]

records_empty = []

print(word_counts("Python, python! SQL"))
print(word_counts_in_order(word_counts("Python, python! SQL")))
print(word_counts("!!!"))

print(all_topics(["python", "sql", "python"], ["sql", "git"]))
print(common_topics(["python", "sql", "python"], ["sql", "git"]))
print(all_topics(["python", "sql", "python"], []))
print(common_topics(["python", "sql", "python"], []))

print(totals_by_category(records))
print(titles_in_category(records, "основное"))
print(titles_in_category(records, ""))
print(totals_by_category(records_empty))