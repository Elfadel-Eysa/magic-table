n = int(input("type an odd number like 3, 5, 7 : "))
if n % 2 == 0:
    print("please type only an odd numbers!")
else:
    magic_square = [[0] * n for _ in range(n)]
    i, j = 0, n // 2
    for num in range(1, n * n + 1):
        magic_square[i][j] = num
        new_i = (i - 1) % n
        new_j = (j + 1) % n
        if magic_square[new_i][new_j] != 0:
            i = (i + 1) % n
        else:
            i, j = new_i, new_j
    print("\n magic square:")
    for row in magic_square:
        print("".join(f"{x:3d}" for x in row))
        magic_sum = n * (n**2 + 1) // 2
    print(f"the sum of each row and colum = {magic_sum}")
            
