import nltk
from pymorphy3 import MorphAnalyzer

with open("input.txt", "r", encoding="utf-8") as file:
    text = file.read()

nltk.download('punkt')
tokens = nltk.word_tokenize(text)

morph = MorphAnalyzer()

parsed_tokens = [morph.parse(token)[0] for token in tokens]

lemmas = [parsed_token.normal_form for parsed_token in parsed_tokens]

pairs = []
for i in range(len(lemmas) - 1):
    word1 = parsed_tokens[i]
    word2 = parsed_tokens[i + 1]

    # Сравниваем только существительные и прилагательные
    if ('NOUN' in word1.tag or 'ADJF' in word1.tag) and ('NOUN' in word2.tag or 'ADJF' in word2.tag):
        # Проверяем совпадение по роду, числу и падежу
        gender1, number1, case1 = word1.tag.gender, word1.tag.number, word1.tag.case
        gender2, number2, case2 = word2.tag.gender, word2.tag.number, word2.tag.case
        
        if gender1 == gender2 and number1 == number2 and case1 == case2:
            pairs.append((word1.normal_form, word2.normal_form))

for pair in pairs:
    print(pair)
