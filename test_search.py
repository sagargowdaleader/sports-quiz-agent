from src.search import search_sport

results = search_sport("Latest cricket rules")

for item in results:
    print(item)