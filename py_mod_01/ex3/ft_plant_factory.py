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
		print("=== Plant Factory Output ===")
		print(f"Created: {self.name}: {self.height}cm, {self.Days} days old")

def main():
	plant3 = Plant("Rose", 25.0, 30)
	plant1 = Plant("Oak", 200.0, 365)
	plant2 = Plant("Cactus", 5.0, 90)
	plant = Plant("Sunflower", 80.0, 45)
	plant4 = Plant("Fern", 15.0, 120)
	
if __name__ == "__main__":
	main()
