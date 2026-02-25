class car:
	wheels = 4
	
	#Constructor
	def _init_(self, brand, model):
		self.brand=brand
		self.model=model
		
	#method
	def display_info(self):
		print(f"{self.brand}{self.model} has {self.wheels} wheels.")
  
mycar = car("Audi", "Toyata")
mycar.display_info()
# print(mycar.brand)
# print(car.wheels)
  