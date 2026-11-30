import sys

def calculate_fuel_cost(quantity, price):
    total_cost = quantity * price
    return total_cost


if __name__ == "__main__":
    fuel_type = sys.argv[1]
    quantity = float(sys.argv[2])
    price = float(sys.argv[3])

    total = calculate_fuel_cost(quantity, price)

    print("Fuel Type:", fuel_type)
    print("Quantity:", quantity, "litres")
    print("Price per Litre: Rs.", price)
    print("Total Fuel Cost: Rs.", total)