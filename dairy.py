name=(str(input("farmers name: ")))
quantity=(int(input("quantity of milk : ")))
price=(int(input("price per litre: 28rs")))
supply=(int(input("supply in litres:50L")))

#Calculate milk per litre and price per litre
calculate = price*supply
print("farmers quantity of milk:", quantity)
print("farmers name:", name)
print("quantity of milk:", quantity)
print("price per litre:", price)
print("milk supplied in litres:", supply)
print("The total payment payable to the farmer is:", calculate)