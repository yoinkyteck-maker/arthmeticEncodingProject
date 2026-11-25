import matplotlib.pyplot as plt
import random, time, string

# from version2and3 import EncoderV3, DecoderV3, showDict, generateDictFromText
from version4 import EncoderV4, DecoderV4, showDict, generateOrder2DictFromText

import sys
sys.set_int_max_str_digits(0) # FOR PROPER USAGE, IT IS BETTER TO HANDLE THE RESULT IN BATCHES SO AS 
# TO AVOID DEALING WITH CONVERSION LIMITS

lengthOfText = []
bitsForString = []
bitsForCompressed = []
timeForCompression = []
timeForDecoding = []
bitsPerCharacter = []

charRange, total = {}, 0
# ======= Letter Prob Predictor =======
with open("wiki_Rubik's Cube.txt") as f:
    trainerText = f.read()
    # charRange, total = generateDictFromText(trainerText)
    charRange = generateOrder2DictFromText(trainerText)

# testWhole = list(trainerText)
# random.shuffle(testWhole)
# testWhole = "".join(testWhole)

testWhole = trainerText

# print(testWhole)

for length in range(1000,20001,1000):
    testText = testWhole[:length]

    # ======= COMPRESSION =======
    startTime = time.perf_counter()

    # compressed = EncoderV3(testText, charRange, total)  # replace with your compress function
    compressed = EncoderV4(testText, charRange)

    timeForCompression.append(time.perf_counter() - startTime)

    # ======= DECODING =======
    startTime = time.perf_counter()

    # decoded = DecoderV3(compressed, length, charRange, total) # replace with your decode function
    decoded = DecoderV4(compressed, length, charRange)

    timeForDecoding.append(time.perf_counter() - startTime)

    # print(testText)
    # print(len(compressed))
    # print(len(decoded) * 8)

    # print()
    # assert decoded == testText #test if its lossless compression

    # print(decoded)
    # print()
    if decoded != testText:
        print("length is",length)
        print(decoded)
        break

    lengthOfText.append(length)
    bitsForString.append(length * 8)
    bitsForCompressed.append(len(compressed))  # assumes compressed is a string of '0'/'1'
    bitsPerCharacter.append(len(compressed) / length)


# ---------- Graph 1: size comparison ----------
plt.figure()
plt.plot(lengthOfText, bitsForString, label="ASCII")
plt.plot(lengthOfText, bitsForCompressed, label="compressed")
plt.xlabel("length of text")
plt.ylabel("bits to represent")
plt.title("Size: ASCII vs compressed")
plt.legend()

# ---------- Graph 2: time taken ----------
plt.figure()
plt.plot(lengthOfText, timeForCompression, label="compression", color="green")
plt.plot(lengthOfText, timeForDecoding, label="decoding", color="red")
plt.xlabel("length of text")
plt.ylabel("time taken (s)")
plt.title("Time: compression vs decoding")
plt.legend()

# ---------- Graph 3: time taken ----------
plt.figure()
plt.plot(lengthOfText, bitsPerCharacter, label="compression", color="green")
plt.xlabel("length of text")
plt.ylabel("bitsPerCharacter")
plt.title("Time: efficiency of compression")
plt.legend()

plt.show(block="false")
