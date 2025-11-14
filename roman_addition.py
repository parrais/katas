def add_romans(*args):

    def check_valid_roman(input):
        checker = True
        for c in input:
            match c:
                case 'I' | 'V' | 'X' | 'L' | 'C' | 'D' | 'M':
                    checker = checker
                case _:
                    return False
        i = 0
        while i < len(input)-1:
            match input[i:i+2]:
                case 'IM' | 'ID' | 'IC' | 'IL' | 'VM' | 'VD' | 'VC' | 'VL' | 'VX' | 'VV' | 'XD' | 'LM' | 'LD' | 'LC' | 'LL' | 'DM' | 'DD':
                    return False
            i += 1
        j = 0
        while j < len(input)-2:
            match input[j:j+3]:
                case 'IXI' | 'IXV' | 'IXX' | 'IXL' | 'IXC' | 'IXD' | 'IXM' | 'IVI' | 'XLX' | 'XCX' | 'XMX' | 'CDC' | 'CMC' | 'XMC' | 'XMD' | 'XML' | 'IIX' | 'IIV' | 'XXL' | 'XXC' | 'XXM' | 'CCM':
                    return False
            j += 1
        k = 0
        while k < len(input)-3:
            match input[k:k+4]:
                case 'IIII' | 'XXXX' | 'CCCC':
                    return False
            k += 1
        return True

    def convert_to_arabic(roman):
        arabic = 0
        i = 0
        while i < len(roman)-1:
            match roman[i:i+2]:
                case 'IV':
                    arabic += 4
                    roman = roman[:i] + '00' + roman[i+2:]
                case 'IX':
                    arabic += 9
                    roman = roman[:i] + '00' + roman[i+2:]
                case 'XL':
                    arabic += 40
                    roman = roman[:i] + '00' + roman[i+2:]
                case 'XC':
                    arabic += 90
                    roman = roman[:i] + '00' + roman[i+2:]
                case 'XM':
                    arabic += 990
                    roman = roman[:i] + '00' + roman[i+2:]
                case 'CD':
                    arabic += 400
                    roman = roman[:i] + '00' + roman[i+2:]
                case 'CM':
                    arabic += 900
                    roman = roman[:i] + '00' + roman[i+2:]
            i += 1
        for c in roman:
            match c:
                case 'M':
                    arabic += 1000
                case 'D':
                    arabic += 500
                case 'C':
                    arabic += 100
                case 'L':
                    arabic += 50
                case 'X':
                    arabic += 10
                case 'V':
                    arabic += 5
                case 'I':
                    arabic += 1
        return arabic

    def convert_to_roman(num):
        match num%10:
            case 1:
                ones = 'I'
            case 2:
                ones = 'II'
            case 3:
                ones = 'III'
            case 4:
                ones = 'IV'
            case 5:
                ones = 'V'
            case 6:
                ones = 'VI'
            case 7:
                ones = 'VII'
            case 8:
                ones = 'VIII'
            case 9:
                ones = 'IX'
            case _:
                ones = ''
        match ((num - num%10)/10)%10:
            case 1:
                tens = 'X'
            case 2:
                tens = 'XX'
            case 3:
                tens = 'XXX'
            case 4:
                tens = 'XL'
            case 5:
                tens = 'L'
            case 6:
                tens = 'LX'
            case 7:
                tens = 'LXX'
            case 8:
                tens = 'LXXX'
            case 9:
                tens = 'XC'
            case _:
                tens = ''
        match ((num - num%100)/100)%10:
            case 1:
                hundreds = 'C'
            case 2:
                hundreds = 'CC'
            case 3:
                hundreds = 'CCC'
            case 4:
                hundreds = 'CD'
            case 5:
                hundreds = 'D'
            case 6:
                hundreds = 'DC'
            case 7:
                hundreds = 'DCC'
            case 8:
                hundreds = 'DCCC'
            case 9:
                hundreds = 'CM'
            case _:
                hundreds = ''   
        thousand_num = int((num - num%1000)/1000)
        thousands = ''
        for x in range(thousand_num):
            thousands += 'M'
        roman = thousands + hundreds + tens + ones
        return roman

    running_total = 0
    for arg in args:
        roman_input = arg.upper()
        if check_valid_roman(roman_input) == False:
            return 'Error: invalid input'
        converted_number = convert_to_arabic(roman_input)
        running_total += converted_number
    roman_result = convert_to_roman(running_total)
    return(roman_result)

if __name__ == '__main__':
    from argparse import ArgumentParser
    parser = ArgumentParser()
    parser.add_argument('romans', nargs='*')
    arguments = parser.parse_args()
    result = add_romans(*arguments.romans)
    print(result)