def print_pattern_table(n):
    print(f"""=== Multiplication Table 1 to {n} ===""")
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            product = i * j
            if product % 3 == 0 and product % 5 == 0 and product % 7 == 0:
                print(f"***{product}***", end="\t")
            elif product % 3 == 0 or product % 5 == 0 or product % 7 == 0:
                print(f"*{product}*", end="\t")
            else:
                print(product, end="\t")
        print()  # new line after each row

    print(f"""=== Triangle Pattern for n={n} ===""")
    for i in range(1, n + 1):
        print("* " * i)


print_pattern_table(10)
print_pattern_table(15)