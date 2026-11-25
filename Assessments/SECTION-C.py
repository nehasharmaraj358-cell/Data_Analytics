stock = {} # main stock 


menu = """
                MENU 
            press 1 for Product Manager 
            press 2 for customer 
            press 3 for exit
        """
status = True
while status:        
    print(menu)
    
    choice = int(input("Enter your role : "))
    if choice  == 1:
        print("Welcome to product mmanagement department ") 
        product_manager_menu = """
                                    MENU 
                        1) Add product 
                        2) View Product 
                        3) Delete Product
                        4) exit 
                    """
        manager_flag = True 
        while manager_flag:
            sub_dict = {} # in detailed dictionary 
            
            print(product_manager_menu)
            manager_choice = int(input("Enter your choice : "))
            if manager_choice == 1:
                product_name = input("Enter product name : ")
                qty = int(input("Enter no. box qty : "))
                price = int(input("Enter price : "))
                
                if product_name in stock.keys():
                    sub_dict["qty"] = stock[product_name]["qty"] + qty
                    sub_dict["price"] = price
                else:
                    sub_dict["qty"] = qty 
                    sub_dict["price"] = price
                    
                stock[product_name] = sub_dict
                print(stock)
            
            elif manager_choice == 2:
                print("view product :")

                print("product name  \t\t  qty.  \t\t price")
                for k in stock.keys():
                    print(f"{k}      no of boxes qty. {stock[k]["qty"]}      per box price : Rs.{stock[k]["price"]}")
            elif manager_choice == 3:
                 product_name = input("enter product name which you want to remove: ")
                 if product_name in stock.keys():
                     stock.pop(product_name)
                    
            
            elif manager_choice == 4:
                manager_flag = False
            
    elif choice ==2:
        print("welcome to the customer department")
        customer_menu = """
                         CUSTOMER MENU
                         1) display all item
                         2)buy product
                         3)view cart
                         4)exit
                         """
        customer_flag = True
    elif choice ==3 :
        status = False
        
    else:
        print("invalid input")
