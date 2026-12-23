class Plant:
	def __init__(self, name, height, Days):
		self.name = name
		self.height = height
		self.Days = Days
	def age(self):
		self.Days = self.Days + 1
	def grow(self):
		self.height = round(self.height + 0.8, 1)
	def show(self):
		print("=== Garden Plant Growth ===")
		print(f"{self.name}: {self.height}cm, {self.Days} days old")
		height_before = self.height
		for i in range(1, 8):
			self.grow()
			self.age()
			print(f"=== Day {i} ===")
			print(f"{self.name}: {self.height}cm, {self.Days} days old")
			print(f"Growth this week: {round(self.height - height_before, 1)}cm")
		
def main():
	plant = Plant("Guava", 23.05, 3)
	plant.show()
	plant2 = Plant("Apple", 129.45, 150)
	plant.show()
if __name__ == "__main__":
	main()
