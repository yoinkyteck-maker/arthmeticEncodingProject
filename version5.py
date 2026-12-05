from collections import Counter
from varname import argname # for debugging
import math, time, random, string
from fractions import Fraction

#helper function
def digits_to_bits(digits):
    return format(int("1" + digits), "b")

def bits_to_digits(bits):
    return str(int(bits, 2))[1:]       # drop the marker 1

def showDict(dictionary):
    print(argname("dictionary"))
    for k,v in dictionary.items():
        print(f"{k}: {v}")

def generateDictFromText(longText):
    #obtain the probability of each character
    charOccurance = Counter(longText)
    charProb = {}
    tot = len(longText)
    for k,v in charOccurance.items():
        charProb[k] = v

    charProb = dict(sorted(charProb.items()))

    #obtain each char range of number line
    charRange = {}
    cum = 0
    for k,v in charProb.items():
        rangeForChar = []
        rangeForChar.append(cum)
        cum += v
        rangeForChar.append(cum)
        charRange[k] = rangeForChar
    return charRange, tot

# showDict(charRange)

def EncoderV3(message , charRange, tot):
    def shift(string, pad):
        save = string[0]
        string = string[1:] + pad
        return string, save

    high, low = "99999", "00000"
    output = ""

    underflow = 0
    lowWhenUnderflow = "0"
    for char in message:
        code_range = int(high) - int(low) + 1 # since it is now inclusive both ends
        #since the range is a float, floor to get int
        high = str(round(int(low) + code_range*charRange[char][1]//tot) - 1).zfill(5) #since inclusive must - 1
        low = str(round(int(low) + code_range*charRange[char][0]//tot)).zfill(5)
        # print(high, low, code_range, output)

        #handle Underflow (Ignore this until u understand the next part)
        while True:
            if low[0] == high[0]:
                low, enc = shift(low, "0")
                high, _enc = shift(high, "9")
                output += str(enc)
    
                if underflow > 0:
                    # check if the resultant low remained the same which means that high converged to the same 
                    # significant digit as low
                    if enc == lowWhenUnderflow:
                        output += "9" * underflow
                    else:
                        output += "0" * underflow                
                    underflow = 0
    
                # print(f"push out {str(enc)}")
                # print(high, low, code_range, output)
            elif int(low[0]) == int(high[0])-1 and low[1] == '9' and high[1] == '0':
                underflow += 1
                lowWhenUnderflow = low[0]
                low = low[0] + low[2:] + "0" #since low is supposed to end in repeating 0s to have inf precision
                high = high[0] + high[2:] + "9" #similarly for high
            else:
                break

        

    output += high[0] # 
    output += "0" * underflow
    # print(output)
    return digits_to_bits(output)

def DecoderV3(encmsg: str, length, charRange, tot):
    encmsg = bits_to_digits(encmsg)

    output = ""
    pos = 5

    def nextDigit():
        nonlocal pos
        d = encmsg[pos] if len(encmsg) > pos else "0"
        pos += 1
        return d

    code = encmsg[:5].ljust(5, "0")[:pos]
    low,high = "00000" , "99999"
    for i in range(length):

        encrange = int(high) - int(low) + 1
        selchar = "x"
        for char, (clo, chi) in charRange.items(): #clo --> character low range 
            newHigh = int(low) + round(encrange*chi//tot - 1) #just like when encoding we calculate the high low ranges
            newLow = int(low) + round(encrange*clo//tot)
            if newLow <= int(code) and newHigh >= int(code):
                selchar = char
                break
        output += selchar
        high, low = str(newHigh).zfill(5), str(newLow).zfill(5)

        
        #account for digit outputting and underflow operations
        while True:
            if low[0] == high[0]:
                #since the first digit is thrown (outputted) when encoding, we mimic that by deleting it
                low = low[1:] + "0"
                high = high[1:] + "9"
                
                #we then also shift the code seen because thats what the encoder did
                code = code[1:] + nextDigit()
            elif int(low[0]) == int(high[0])-1 and low[1] == '9' and high[1] == '0':
                # no need to store amount of digits that underflowed as we are not outputing any encoded msg 
                # we are only finding the decoded msg and the recieved encoded message had the 0 and 9s accounted
                low  = low[0]  + low[2:]  + "0"
                high = high[0] + high[2:] + "9"
                code = code[0] + code[2:] + nextDigit()
            else:
                break
    return output

provider = "vwat is this i tell u how many times already. no personal device abcdefghijklmnopqrstuvwxyz"
message = "good morning"
bits = len(message.encode("utf-8")) * 8
print(bits)

charRange, tot = generateDictFromText(provider)
startTime = time.perf_counter()
result = EncoderV3(message, charRange, tot)
# print( time.perf_counter() - startTime)
print(result)
print(len(result) - 1)
msglength = len(message)

print(DecoderV3(result, msglength, charRange, tot)[:100] + "/end")
print("bits per character: " + str((len(result) - 1) / len(message)))


