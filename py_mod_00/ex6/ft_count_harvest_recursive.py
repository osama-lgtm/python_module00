def ft_count_harvest_recursive(i = 0, days = 0):
	if (i == 0):
		days = int(input("Days until harvest: "))
	if (i < days):
		print(f"Day {i + 1}")
		i += 1
		ft_count_harvest_recursive(i, days)
