text = ""
with open("2026/1/input.txt", "r") as f:
    text = f.read()
values = text.splitlines()

tally = {}
for x in values:
    tally[x] = tally.get(x, 0) + 1

sorted_tally = sorted(tally.items(), key=lambda item: item[1], reverse=True)

a, b, c = int(sorted_tally[0][0]), int(sorted_tally[1][0]), int(sorted_tally[2][0])
answerA = a * b * c

print("Answer A:", answerA)

sorted_tally = sorted(tally.items(), key=lambda item: item[1], reverse=False)

a, b, c = int(sorted_tally[0][0]), int(sorted_tally[1][0]), int(sorted_tally[2][0])
answerB = a * b * c
print("Answer B:", answerB)
