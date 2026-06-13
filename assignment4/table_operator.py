def operator():
    number = int(input())
    table = []
    filtered_rows = []

    for i in range(number + 1):
        table.append(input().split(','))
    m = int(input())

    new_table = [table[0]]
    for i in range(m):
        operation = input().split(' ', 1)
        command = operation[0]

        if command == "filter":
            col, val = operation[1].split("=")
            if col in table[0]:
                col_index = table[0].index(col)
                filtered_rows = [table[0]]
                for row in table[1:]:
                    if row[col_index] == val:
                        filtered_rows.append(row)

                    table = filtered_rows

        elif command == "append":
            row = operation[1].split(',')
            if len(row) == len(table[0]):
                table.append(row)

        elif command == "delete":
            index = int(operation[1])
            if 1 <= index <= len(table) - 1:
                table.pop(index)

    rows_string = []
    for row in table:
        join_row = ','.join(row)
        rows_string.append(join_row)
    result = '\n'.join(rows_string)
    print(result)


operator()
