def poly_div(dividend, divisor):

    # Copy dividend so original isn't modified
    temp = dividend[:]

    # Loop through dividend
    for i in range(len(dividend) - len(divisor) + 1):

        # If leading bit is 1
        if temp[i] == 1:

            # XOR divisor with current section
            for j in range(len(divisor)):
                temp[i + j] ^= divisor[j]

    # Remainder is last bits
    remainder = temp[-(len(divisor)-1):]

    return remainder