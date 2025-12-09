from words import toxic_words, positive_words

comment = input("Napisz komentarz: ")

toxic_count = 0
positive_count = 0

words = comment.lower().split()

for word in words:
    if word in toxic_words:
        toxic_count += 1
    if word in positive_words:
        positive_count += 1

print(f"Toksyczne słowa: {toxic_count}")
print(f"Pozytywne słowa: {positive_count}")

if toxic_count > positive_count:
    print("Komentarz oceniony jako NEGATYWNY 😡")
elif positive_count > toxic_count:
    print("Komentarz oceniony jako POZYTYWNY 😊")
else:
    print("Komentarz oceniony jako NEUTRALNY 😐")

total = toxic_count + positive_count

if total > 0:
    positivity = (positive_count / total) * 100
    print(f"Poziom pozytywności: {positivity:.1f}%")
