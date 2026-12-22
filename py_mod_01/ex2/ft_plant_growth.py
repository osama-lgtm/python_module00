class Plant:
	def __init__(self, name, height, Days):
		self.name = name
		self.height = height
		self.Days = Days
	def show(self):
		print(f"{self.name}: {self.height}cm, {self.Age} days old")
	def age(self, Days):
		self.Days = Days + 1
	def grow(self, height):
		self.height = round(height + 0.8, 1)

def main():
	plant = Plant("Guava", 23.05, 3)
	print("=== Garden Plant Growth ===")
	print(f"{plant.name}: {plant.height}cm, {plant.Days} days old")
	height_before = plant.height
	for i in range(1, 8):
		plant.grow(plant.height)
		plant.age(plant.Days)
		print(f"=== Day {i} ===")
		print(f"{plant.name}: {plant.height}cm, {plant.Days} days old")
	print(f"Growth this week: {round(plant.height - height_before, 1)}cm")

if __name__ == "__main__":
	main()
