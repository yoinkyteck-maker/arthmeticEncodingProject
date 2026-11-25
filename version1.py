"""
    Version 1 relies on letter frequency in the english language and uses fractions to 
    precisely represent real numbers. It then converts the real number approximately into 
    a binary value that falls within range as any value within the range of the current 
    character defaults to it. E.g if the range of A is 0 to 0.2, the float 001 can represent
    it as it is 0.125
"""
from fractions import Fraction
import math

# uses frequency of alphabets in general text to determine probabiity
letterFreq = {
    'E': 12.7, 'T': 9.1, 'A': 8.2, 'O': 7.5, 'I': 7.0, 'N': 6.7,
    'S': 6.3, 'H': 6.1, 'R': 6.0, 'D': 4.3, 'L': 4.0, 'C': 2.8,
    'U': 2.8, 'M': 2.4, 'W': 2.4, 'F': 2.2, 'G': 2.0, 'Y': 2.0,
    'P': 1.9, 'B': 1.5, 'V': 1.0, 'K': 0.8, 'J': 0.15, 'X': 0.15,
    'Q': 0.10, 'Z': 0.07,
}

letterProbs = {k: Fraction(str(v)) / Fraction(100.17) for k,v in letterFreq.items()}
letterPos = {}
tot = Fraction(0)
for k,v in letterProbs.items():
    letterPos[k] = tot
    tot += v

def EncoderV1(text):
    text = text.upper()
    position = Fraction(0)
    range = Fraction(1)
    for character in text:
        charPos = letterPos[character] # this is the position of the character after normalising to 1
        position += range * charPos # imagine the range was from 0 to 1 
        range *= letterProbs[character] #next range of 0 to 1 is the probability of the prev char since we know the prev char is already chosen
    return position, range

def RepresentWithinRange(fracValue: Fraction, range):
    # takes in the exact value and converts it to an efficient float within the tolerance range
    k = max(0, fracValue.denominator.bit_length() - fracValue.numerator.bit_length() - 1) # just an approximation of the smallest bits needed to be precise enough
    runVal = 2**k
    while True:
        m = math.ceil(fracValue * runVal)
        if Fraction( m , runVal ) < fracValue + range: #since we rounded up the denominator, we only have to check that it is not bigger
            break
        k += 1
        runVal *= 2

    #k value
    if k == 0:
        return '0'
    return format(m , f"0{k}b")

text = "whateveryouwanttoput" #no spaces are considered right now
result, range = EncoderV1(text) 
result = RepresentWithinRange(result, range)

