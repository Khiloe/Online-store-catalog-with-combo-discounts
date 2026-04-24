#part 2: Online store catalog with combo discounts
#Items: Item 1 = 200.0, Item 2 = 400.0, Item 3 = 600.0
#Discounts: Combo (2 items0 = 10% off, Gift pack (3 items) = 25% off
def display_catalog():
    # Item prices
    item1 = 200.0
    item2 = 400.0
    item3 = 600.0

    #Combo packs (10% discount)
    combo1 = (item1 + item2) * 0.90 #item 1+2
    combo2 = (item2 + item3) * 0.90 #item 2+3
    combo3 = (item1 + item3) * 0.90 #item 1+3

    #Gift pack (25% discount)
    gift_pack = (item1 + item2 + item3) * 0.75 #Item 1+2+3

    print("online store")
    print("---")
    print("Product(S)    Price")
    print("Item 1    200.0")
    print("Item 2    400.0")
    print("Item 3    600.0")
    print("Combo 1(Item 1 + 2)  540.0")
    print("Combo 2(Item 2 + 3)  900.0")
    print("Combo 3(Item 1 + 3)  720.0")
    print("Combo 4(Item 1 + 2 + 3) 900.0")
    print()
    print("For delivery Contact:98764678899")
# Call the function
display_catalog()