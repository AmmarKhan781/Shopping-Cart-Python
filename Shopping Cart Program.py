Fruits = ["apples", "bananas", "tomatoes"]
Vegetables = ["carrots", "spinach", "broccoli", "potatoes"]
Foods =  ["chicken", "rice", "pasta", "bread", "cheese", "yogurt", "almonds", "fish", "eggs"]  
foods =[]
prices = []
total = 0
print("Fruits Available:")
for x in Fruits:
    print(x, end=' ')
print("\nVegetables Available:")
for x in Vegetables:
    print(x, end=' ')
print("\nFoods Available:")
for x in Foods:
    print(x, end=' ')
while 1:
    food = input("Enter the Item to buy to Buy(Q to end): ")
    if food.lower() == 'q':
        break
    else:
        price = float(input("Enter Price of Item: $"))
        foods.append(food)
        prices.append(price)
for y in prices:
    total += y
print("-------- Your Cart --------")
for x in foods:
    print(x, end=' ')
print(f"\nYour Total Bill is ${total:.2f}")
print("------- Thank You for Shopping😊 -------")