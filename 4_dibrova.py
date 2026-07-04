array = [2, 3, 6, 9, 11, 12, 12, 12, 14, 20, 26, 26, 33, 34, 38, 41]

print(f"Масив {len(array)} елементів:")
print(" ".join(map(str, array)))

is_sorted = all(array[i] <= array[i + 1] for i in range(len(array) - 1))

if not is_sorted:
    print("Помилка: компоненти масиву не впорядковані за неспаданням.")
else:
    x = int(input("Введіть ціле число: "))

    found_index = None

    for i in range(len(array) - 1):
        if array[i] <= x <= array[i + 1]:
            found_index = i
            break

    if found_index is not None:
        print(f"Номер елемента: {found_index}")
        print(f"{array[found_index]} <= {x} <= {array[found_index + 1]}")
    else:
        print("Такого номера компонента масиву не існує.")