import matplotlib.pyplot as plt
import random, time, string

from version2and3 import EncoderV3, DecoderV3, showDict, generateDictFromText

#THERE IS AN AUTOCLOSE AFTER 60 SECONDS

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
    charRange, total = generateDictFromText(trainerText)

testWhole = list(trainerText)
random.shuffle(testWhole)
testWhole = "".join(testWhole)

for length in range(1,100,10):
    testText = testWhole[:length]

    # ======= COMPRESSION =======
    startTime = time.perf_counter()

    compressed = EncoderV3(testText, charRange, total)  # replace with your compress function

    timeForCompression.append(time.perf_counter() - startTime)

    # ======= DECODING =======
    startTime = time.perf_counter()

    decoded = DecoderV3(compressed, length, charRange, total) # replace with your decode function

    timeForDecoding.append(time.perf_counter() - startTime)

    # print(testText)
    # print(len(compressed))
    # print(len(decoded) * 8)

    # print()
    # assert decoded == testText #test if its lossless compression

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
