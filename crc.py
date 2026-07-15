def xor(a, b):
    result = ""
    for i in range(1, len(b)):
        if a[i] == b[i]:
            result += "0"
        else:
            result += "1"
    return result
def mod2div(dividend, divisor):
    pick = len(divisor)
    tmp = dividend[0:pick]
    while pick < len(dividend):
        
        if tmp[0] == '1':
            tmp = xor(divisor, tmp) + dividend[pick]
        else:
            tmp = xor('0' * len(divisor), tmp) + dividend[pick]
        pick += 1

    if tmp[0] == '1':
        tmp = xor(divisor, tmp)
    else:
        tmp = xor('0' * len(divisor), tmp)
    return tmp

data = input("Enter binary data: ")
crc12_poly = "1100000001111"
crc16_poly = "11000000000000101"
crc_ccitt_poly = "10001000000100001"
print("\nChoose Polynomial")
print("1. CRC-12")
print("2. CRC-16")
print("3. CRC-CCITT")
choice = input("Enter choice (1/2/3): ")

if choice == "1":
    poly = crc12_poly
    name = "CRC-12"
elif choice == "2":
    poly = crc16_poly
    name = "CRC-16"
else:
    poly = crc_ccitt_poly
    name = "CRC-CCITT"

padded_data = data + "0" * (len(poly) - 1)
crc = mod2div(padded_data, poly)
codeword = data + crc
print("\nSender Side : ")
print("Original Data :", data)
print("Generated Poly:", name, "(", poly, ")")
print("CRC           :", crc)
print("Codeword      :", codeword)
remainder = mod2div(codeword, poly)
print("\nReceiver Side: ")
print("Remainder after verification:", remainder)

if int(remainder) == 0:
    print("Result: Codeword is VALID")
else:
    print("Result: Codeword is INVALID")

tampered = list(codeword)
tampered[0] = '1' if tampered[0] == '0' else '0'
tampered = "".join(tampered)
print("\nTampered Codeword:", tampered)
tampered_rem = mod2div(tampered, poly)
print("Remainder:", tampered_rem)

if int(tampered_rem) == 0:
    print("Result: Tampered Codeword is VALID")
else:
    print("Result: Tampered Codeword is NOT VALID")



