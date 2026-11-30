
def calculate_fuel_bill(fuel_type, quantity, price_per_litre):
    total_fuel = quantity * price_per_litre
    return total_fuel


fuel_type = input("Enter fuel type (Petrol/Diesel): ")
quantity = float(input("Enter quantity in litres: "))
price_per_litre = float(input("Enter price per litre: "))
vehicle_tyre_air_price = float(input("Enter vehicle tyre air price: "))

total_fuel = calculate_fuel_bill(
    fuel_type, quantity, price_per_litre
)

total_bill = total_fuel + vehicle_tyre_air_price

print("\n----- Fuel Purchase Details -----")
print("Fuel Type:", fuel_type)
print("Quantity:", quantity, "litres")
print("Price per Litre: Rs.", price_per_litre)
print("Total Fuel Amount: Rs.", total_fuel)
print("Vehicle Tyre Air Price: Rs.", vehicle_tyre_air_price)
print("Total Bill Amount: Rs.", total_bill)
