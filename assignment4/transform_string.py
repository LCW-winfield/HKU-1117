def transform_string(user_input):
    space = 0
    New_list = []
    for char in user_input:
        if char.isalpha():
            if space % 2 == 0:
                New_list.append(char.upper())
            else:
                New_list.append(char.lower())
                space += 1
        else:
            New_list.append(char)

    result = ''.join(New_list)
    word = result.split(' ')
    reversed_char = word[::-1]
    reversed_result = ' '.join(reversed_char)
    return reversed_result


user_input = input()
print(transform_string(user_input))
