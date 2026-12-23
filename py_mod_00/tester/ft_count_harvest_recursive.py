def ft_count_harvest_recursive(i: int = 0, days: int = 0) -> None:
    if (i == 0):
        days = int(input("Days until harvest: "))
    if (i < days):
        print(f"Day {i + 1}")
        i = i + 1
        ft_count_harvest_recursive(i, days)
    if (i == days + 1):
        print("Harvest time!")

