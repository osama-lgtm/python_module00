class Plant:
	def __init__(self, name, height, Age):
		self.name = name
		self.height = height
		self.Age = Age
	def show(self):
		print(f"{self.name}: {self.height}cm, {self.Age} days old")

def main():
	plant1 = Plant("Rose", 25, 30)
	plant2 = Plant("Sunflower", 80, 45)
	plant3 = Plant("Cactus", 15, 125)
	print("=== Garden Plant Registry ===")
	plant1.show()
	plant2.show()
	plant3.show()

if __name__ == "__main__":
	main()
