from nltk.tokenize import sent_tokenize, word_tokenize

# Stopwords
from nltk.corpus import stopwords

# Stemming
from nltk.stem import PorterStemmer

# Lemmatization
from nltk.stem import WordNetLemmatizer

# Regular Expressions
import re

# String Operations
import string
# NLTK
import nltk
nltk.download("punkt")
nltk.download("punkt_tab")
nltk.download("stopwords")
nltk.download("wordnet")
nltk.download("omw-1.4")
text = """
Machine Learning is one of the most important fields of Artificial Intelligence.
It enables computers to learn from data without being explicitly programmed.
Today, Machine Learning is used in healthcare, banking, education, e-commerce,
cybersecurity, self-driving cars, and recommendation systems.

Students study Machine Learning because it helps solve real-world problems.
However, before applying any machine learning algorithm,
the textual data must be cleaned and preprocessed.
Text preprocessing improves the quality of data by removing unnecessary
symbols, stopwords, punctuation, numbers, and extra spaces.
"""

print("Original Corpus")
print(text)

sentences = sent_tokenize(text)

print("Sentence Tokenization")
print("-"*50)

for i, sentence in enumerate(sentences, start=1):
    print(f"Sentence {i}: {sentence}")

words = word_tokenize(text)

print("Word Tokenization")
print("-"*50)

print(words)
['Machine', 'Learning', 'is', 'one', 'of', 'the', 'most', 'important', 'fields', 'of', 'Artificial', 'Intelligence', '.', 'It', 'enables', 'computers', 'to', 'learn', 'from', 'data', 'without', 'being', 'explicitly', 'programmed', '.', 'Today', ',', 'Machine', 'Learning', 'is', 'used', 'in', 'healthcare', ',', 'banking', ',', 'education', ',', 'e-commerce', ',', 'cybersecurity', ',', 'self-driving', 'cars', ',', 'and', 'recommendation', 'systems', '.', 'Students', 'study', 'Machine', 'Learning', 'because', 'it', 'helps', 'solve', 'real-world', 'problems', '.', 'However', ',', 'before', 'applying', 'any', 'machine', 'learning', 'algorithm', ',', 'the', 'textual', 'data', 'must', 'be', 'cleaned', 'and', 'preprocessed', '.', 'Text', 'preprocessing', 'improves', 'the', 'quality', 'of', 'data', 'by', 'removing', 'unnecessary', 'symbols', ',', 'stopwords', ',', 'punctuation', ',', 'numbers', ',', 'and', 'extra', 'spaces', '.']

lower_words = [word.lower() for word in words]

print("Lowercase Words")
print("-"*50)

print(lower_words)
['machine', 'learning', 'is', 'one', 'of', 'the', 'most', 'important', 'fields', 'of', 'artificial', 'intelligence', '.', 'it', 'enables', 'computers', 'to', 'learn', 'from', 'data', 'without', 'being', 'explicitly', 'programmed', '.', 'today', ',', 'machine', 'learning', 'is', 'used', 'in', 'healthcare', ',', 'banking', ',', 'education', ',', 'e-commerce', ',', 'cybersecurity', ',', 'self-driving', 'cars', ',', 'and', 'recommendation', 'systems', '.', 'students', 'study', 'machine', 'learning', 'because', 'it', 'helps', 'solve', 'real-world', 'problems', '.', 'however', ',', 'before', 'applying', 'any', 'machine', 'learning', 'algorithm', ',', 'the', 'textual', 'data', 'must', 'be', 'cleaned', 'and', 'preprocessed', '.', 'text', 'preprocessing', 'improves', 'the', 'quality', 'of', 'data', 'by', 'removing', 'unnecessary', 'symbols', ',', 'stopwords', ',', 'punctuation', ',', 'numbers', ',', 'and', 'extra', 'spaces', '.']

words_no_punctuation = [
    word for word in lower_words
    if word not in string.punctuation
]

print("After Removing Punctuation")
print("-"*50)

print(words_no_punctuation)
['machine', 'learning', 'is', 'one', 'of', 'the', 'most', 'important', 'fields', 'of', 'artificial', 'intelligence', 'it', 'enables', 'computers', 'to', 'learn', 'from', 'data', 'without', 'being', 'explicitly', 'programmed', 'today', 'machine', 'learning', 'is', 'used', 'in', 'healthcare', 'banking', 'education', 'e-commerce', 'cybersecurity', 'self-driving', 'cars', 'and', 'recommendation', 'systems', 'students', 'study', 'machine', 'learning', 'because', 'it', 'helps', 'solve', 'real-world', 'problems', 'however', 'before', 'applying', 'any', 'machine', 'learning', 'algorithm', 'the', 'textual', 'data', 'must', 'be', 'cleaned', 'and', 'preprocessed', 'text', 'preprocessing', 'improves', 'the', 'quality', 'of', 'data', 'by', 'removing', 'unnecessary', 'symbols', 'stopwords', 'punctuation', 'numbers', 'and', 'extra', 'spaces']

words_no_numbers = [
    word for word in words_no_punctuation
    if word.isalpha()
]

print("After Removing Numbers")
print("-"*50)

print(words_no_numbers)
['machine', 'learning', 'is', 'one', 'of', 'the', 'most', 'important', 'fields', 'of', 'artificial', 'intelligence', 'it', 'enables', 'computers', 'to', 'learn', 'from', 'data', 'without', 'being', 'explicitly', 'programmed', 'today', 'machine', 'learning', 'is', 'used', 'in', 'healthcare', 'banking', 'education', 'cybersecurity', 'cars', 'and', 'recommendation', 'systems', 'students', 'study', 'machine', 'learning', 'because', 'it', 'helps', 'solve', 'problems', 'however', 'before', 'applying', 'any', 'machine', 'learning', 'algorithm', 'the', 'textual', 'data', 'must', 'be', 'cleaned', 'and', 'preprocessed', 'text', 'preprocessing', 'improves', 'the', 'quality', 'of', 'data', 'by', 'removing', 'unnecessary', 'symbols', 'stopwords', 'punctuation', 'numbers', 'and', 'extra', 'spaces']

stop_words = set(stopwords.words("english"))

filtered_words = [
    word for word in words_no_numbers
    if word not in stop_words
]

print("After Stopword Removal")
print("-"*50)

print(filtered_words)

['machine', 'learning', 'one', 'important', 'fields', 'artificial', 'intelligence', 'enables', 'computers', 'learn', 'data', 'without', 'explicitly', 'programmed', 'today', 'machine', 'learning', 'used', 'healthcare', 'banking', 'education', 'cybersecurity', 'cars', 'recommendation', 'systems', 'students', 'study', 'machine', 'learning', 'helps', 'solve', 'problems', 'however', 'applying', 'machine', 'learning', 'algorithm', 'textual', 'data', 'must', 'cleaned', 'preprocessed', 'text', 'preprocessing', 'improves', 'quality', 'data', 'removing', 'unnecessary', 'symbols', 'stopwords', 'punctuation', 'numbers', 'extra', 'spaces']

stemmer = PorterStemmer()

stemmed_words = [
    stemmer.stem(word)
    for word in filtered_words
]

print("After Stemming")
print("-"*50)

print(stemmed_words)

['machin', 'learn', 'one', 'import', 'field', 'artifici', 'intellig', 'enabl', 'comput', 'learn', 'data', 'without', 'explicitli', 'program', 'today', 'machin', 'learn', 'use', 'healthcar', 'bank', 'educ', 'cybersecur', 'car', 'recommend', 'system', 'student', 'studi', 'machin', 'learn', 'help', 'solv', 'problem', 'howev', 'appli', 'machin', 'learn', 'algorithm', 'textual', 'data', 'must', 'clean', 'preprocess', 'text', 'preprocess', 'improv', 'qualiti', 'data', 'remov', 'unnecessari', 'symbol', 'stopword', 'punctuat', 'number', 'extra', 'space']


lemmatizer = WordNetLemmatizer()

lemmatized_words = [
    lemmatizer.lemmatize(word)
    for word in filtered_words
]

print("After Lemmatization")
print("-"*50)

print(lemmatized_words)
['machine', 'learning', 'one', 'important', 'field', 'artificial', 'intelligence', 'enables', 'computer', 'learn', 'data', 'without', 'explicitly', 'programmed', 'today', 'machine', 'learning', 'used', 'healthcare', 'banking', 'education', 'cybersecurity', 'car', 'recommendation', 'system', 'student', 'study', 'machine', 'learning', 'help', 'solve', 'problem', 'however', 'applying', 'machine', 'learning', 'algorithm', 'textual', 'data', 'must', 'cleaned', 'preprocessed', 'text', 'preprocessing', 'improves', 'quality', 'data', 'removing', 'unnecessary', 'symbol', 'stopwords', 'punctuation', 'number', 'extra', 'space']

final_corpus = " ".join(lemmatized_words)

print("Final Clean Corpus")
print("-"*50)

print(final_corpus)

with open("final_corpus.txt", "w", encoding="utf-8") as file:
    file.write(final_corpus)

print("courpus saved sucessfully!")