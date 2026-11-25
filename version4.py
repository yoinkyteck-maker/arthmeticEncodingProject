"""
    Version 4 will implement finite context modeling where it simply uses the last seen character to aid in
    the prediction
"""

from collections import Counter
from varname import argname # for debugging
import math, time, random, string
from fractions import Fraction

#helper function
def digits_to_bits(digits):
    return format(int("1" + digits), "b")

def bits_to_digits(bits):
    return str(int(bits, 2))[1:]      

def showDict(dictionary):
    print(argname("dictionary"))
    for k,v in dictionary.items():
        print(f"{k}: {v}")

def generateOrder2DictFromText(longText):
    unique = set(longText)
    CharOccurance = {i:{} for i in unique}
    CharOccurance["-1"] = {}
    CharTots = {i:0 for i in unique}
    CharTots["-1"] = len(unique)
    for char in unique:
        CharOccurance["-1"][char] = 1
    for char in unique:
        for char2 in unique:
            CharOccurance[char][char2] = 1
            CharTots[char] = len(unique)
    prevChar = "-1"
    for char in longText:
        CharTots[prevChar] += 1    
        CharOccurance[prevChar][char] += 1
        prevChar = char
    for dictkey, dic in CharOccurance.items(): 
        cum = 0
        for char, counts in dic.items():
            rangeForChar = []
            rangeForChar.append(cum)
            cum += counts / CharTots[dictkey]
            rangeForChar.append(cum)
            CharOccurance[dictkey][char] = rangeForChar
    return CharOccurance


# dick = generateOrder2DictFromText("hello i am here to assist you in tray collection")
# showDict(dick)


def EncoderV4(message , charRange):
    def shift(string, pad):
        save = string[0]
        string = string[1:] + pad
        return string, save

    high, low = "99999", "00000"
    output = ""

    underflow = 0
    lowWhenUnderflow = "0"
    prevchar = "-1"
    for char in message:
        code_range = int(high) - int(low) + 1 # since it is now inclusive both ends
        #since the range is a float, floor to get int
        chigh = charRange[prevchar][char][1]
        clow = charRange[prevchar][char][0]
        high = str(round(int(low) + code_range*chigh  - 1)).zfill(5) #since inclusive must - 1
        low = str(round(int(low) + code_range*clow)).zfill(5)
        prevchar = char
        # print(high, low, code_range, output)

        #handle Underflow (Ignore this until u understand the next part)
        while True:
            if low[0] == high[0]:
                #once the most significant digit of low and high match, no encoding can change it
                #reason is that charRanges are < 1 so the result is always smaller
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
                # the 5 digits is not enough to handle calculations like low = 59999 and high = 60000
                # so we store the number of 0 and 9s and then pretend its not there
                # this is because if the significant digit of low and high settles to 5, it means they
                # all remain at 9 while if it settles to 6, the addition of 1 to all the 9s in low turn 
                # them into 0s and so we output all 0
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

# message2 = "BILL GATES"
# result = EncoderV3(message2, charRange)
# msglength = len(message2)
# # print(result)

def DecoderV4(encmsg: str, length, charRange):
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
    prevchar = "-1"
    for i in range(length):
        # pretend to be the encoder and test all characters to obtain the 
        # !!! FIRST !!! letter encoded since it is unaffected by future encodings
        # then we applying its encoding effect we can get a low and high value
        # that mimics what encoding the first letter looks like ("B" in "BILL GATES")
        # then we can repeat testing all letters to find the rest of the message
        # try to think of it from front to back, we are NOT UNDOING the encoder, 
        # rather we are mimicing it

        encrange = int(high) - int(low) + 1
        selchar = "x"
        for char, cdict in charRange.items(): #clo --> character low range 
            chi = charRange[prevchar][char][1]
            clo = charRange[prevchar][char][0]

            newHigh =  round(int(low) + encrange*chi - 1) #just like when encoding we calculate the high low ranges
            newLow = round(int(low) +  encrange*clo)
            

            if newLow <= int(code) and newHigh >= int(code):
                selchar = char
                break
        output += selchar
        prevchar = selchar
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

# provider = "vwat is this i tell u how many times already. no personal device abcdefghijklmnopqrstuvwxyz"
# message = "ohayou sekai good morning world o"
# bits = len(message.encode("utf-8")) * 8
# print(bits)

# charRange= generateOrder2DictFromText(provider)
# startTime = time.perf_counter()
# result = EncoderV4(message, charRange)
# print( time.perf_counter() - startTime)
# print(result)
# print(len(result) - 1)
# msglength = len(message)

# print(DecoderV4(result, msglength, charRange)[:100] + "/end")
# print("bits per character: " + str((len(result) - 1) / len(message)))


