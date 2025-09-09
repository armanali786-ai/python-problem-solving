# 29. Write a Python program to sort words in alphabetical order.

def sort_sentence(sentence):
    word = sentence.split()
    word.sort()
    return " ".join(word)

sentence = sort_sentence("aarman cat bakari zebra aaaasmaan")
print(sentence)
