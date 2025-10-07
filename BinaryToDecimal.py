def binaryToDecimal(binaryInput):
    decimalValue = 0
    binaryInput = binaryInput[::-1] 
    for i in range(len(binaryInput)):
        if binaryInput[i] == '1':
            decimalValue += 2**i
    return decimalValue

binary = input("Input binary number: ")
print("Decimal equivalent:", binaryToDecimal(binary))
