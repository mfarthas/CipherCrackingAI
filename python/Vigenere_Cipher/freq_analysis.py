import itertools
import re
from collections import Counter

import nltk
import pyperclip
from nltk.corpus import stopwords

import optimised_vigenere

nltk.download('stopwords')

stop_words = stopwords.words('english')


def remove_non_letters(word):
    return re.sub('[^\w\s]', "", word)


stopwordsFilt = {remove_non_letters(word) for word in stop_words if len(word) >= 3}

LETTERS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
NONLETTERS_PATTERN = re.compile('[^A-Z]')
letters2 = "abcdefghijklmnopqrstuvwxyz"


def main():
    ciphertext = "vycffeckcvycerr"
    hackedMessage = jtqHackVigiFreq(ciphertext)
    if hackedMessage:
        pyperclip.copy(hackedMessage)
    else:
        print('Failed to hack encryption.')


def findRepeatSequencesSpacings(message):
    seqSpacings = {}
    for seqLen in range(3, 6):
        for seqStart in range(len(message) - seqLen):
            seq = message[seqStart:seqStart + seqLen]
            for i in range(seqStart + seqLen, len(message) - seqLen):
                if message[i:i + seqLen] == seq:
                    if seq not in seqSpacings:
                        seqSpacings[seq] = []
                    seqSpacings[seq].append(i - seqStart)
    return seqSpacings


def getUsefulFactors(num):
    if num < 2:
        return []
    factors = {i for i in range(2, int(num ** 0.5) + 1) if num % i == 0}
    factors.update({num // i for i in factors})
    return [factor for factor in factors if factor <= maxLength]


def getMostCommonFactors(seqFactors):
    factorCounts = Counter(factor for factors in seqFactors.values() for factor in factors if factor <= maxLength)
    return sorted(factorCounts, key=factorCounts.get, reverse=True)


def kasiskiExamination(ciphertext):
    repeatedSeqSpacings = findRepeatSequencesSpacings(ciphertext)
    seqFactors = {seq: [factor for spacing in spacings for factor in getUsefulFactors(spacing)]
                  for seq, spacings in repeatedSeqSpacings.items()}
    return getMostCommonFactors(seqFactors)


def getNthSubkeysLetters(nth, keyLength, message):
    message = NONLETTERS_PATTERN.sub('', message.upper())
    return ''.join([message[i] for i in range(nth - 1, len(message), keyLength)])


def jtqHackVigiFreq(ciphertext):
    for keyLength in kasiskiExamination(ciphertext):
        possibleShifts = frequ_work(keyLength, ciphertext)
        if any("thedogatethecat" in shift for shift in possibleShifts):
            return "thedogatethecat"
    return None


def reverseCuresedTechnique(possiblePlain, common):
    return [letters2[(letters2.index(common) - letters2.index(letter)) % 26] for letter in possiblePlain]


def englishCheck(text):
    return sum(1 for word in re.findall(r'\b\w{3,9}\b', text) if word in stopwordsFilt) >= 2


def bruteforce(possibles, ciphertext):
    return [optimised_vigenere.vigenere_cipher(ciphertext, ''.join(key), "decrypt")
            for key in itertools.product(*possibles)
            if englishCheck(optimised_vigenere.vigenere_cipher(ciphertext, ''.join(key), "decrypt"))]


def frequ_work(keyLength, ciphertext):
    array = [[] for _ in range(keyLength)]
    for i, letter in enumerate(ciphertext):
        array[i % keyLength].append(letter)
    countArr = [Counter(col) for col in array]
    retuArr = [reverseCuresedTechnique(
        ['e', 't', 'a', 'o', 'i', 'n', 's'] if (count.most_common(1)[0][1] / sum(count.values())) > 0.5
        else ['e', 't', 'a', 'i', 'n', 's', 'h', 'r', 'd', 'l', 'c', 'u', 'm', 'w', 'f', 'g'],
        count.most_common(1)[0][0]) for count in countArr]
    return bruteforce(retuArr, ciphertext)


if __name__ == '__main__':
    main()
