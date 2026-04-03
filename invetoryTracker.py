products ={}

while True:
    print("""   1. Show all products
    2. Add a product
    3. Update a product
    4. Remove a product
    5. Exit""")
    
    opt = int(input("Enter your choice: "))

    if opt == 1:
        print("This is all of the prducts.")
        for i, (item, qty) in enumerate(products.items(), start= 1):
            print(f" {i}.Item:{item.title()} | Quantity: {qty}")
    elif opt == 2:
        print("Add a product.")
        item = input("Product name: ").lower()
        qty = int(input("Product quantity: "))

        products[item] = qty
        
        print(f"Product {item} with Quantity of {qty} is successfully added.")
    
    elif opt == 3:
        print("Update a product.")
        check_item = input("Enter the product name: ").lower()

        if check_item in products:
            qty = int(input("Enter quantity to add (use negative to reduce): "))
            products[check_item] += qty
            print(f"{check_item.title()} updated! New quantity: {products[check_item]}")
        else:
            print(f"{check_item.title()} to update does not exist.")
            

    elif opt == 4:
        print("Remove a product.")
        remove_product = input("Enter the name of the product to remove:").lower()

        if remove_product in products:
            del products[remove_product]
            print(f"{remove_product.title()} has been removed from inventory!")
        else:
            print(f"{remove_product} to remove not existing.")
            

    elif opt == 5:
        print("Thanks for using..")
        break


