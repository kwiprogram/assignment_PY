print('Detect key process: ')
key = int(input('choose number [0 to 9]: '))

match(key):
    case 1:
        print("number: 1")
    case 2:
        print('number: 2')
    case 3:
        print('number: 3')
    case 4:
        print('number: 4')
    case 5:
        print('number: 5')
    case 6:
        print('number: 6')
    case 7:
        print('number: 7')
    case 8:
        print('number: 8')
    case 9:
        print('number: 9')
    case _:
        print('Not allowed')
