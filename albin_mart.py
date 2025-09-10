menu = [{
    "item":"bread",
    "price":40,
    "quantity":5
     },{   
    "item":"jam",
    "price":30,
    "quantity":4
    },{   
    "item":"nutella",
    "price":200,
    "quantity":6
    },{   
    "item":"coke",
    "price":30,
    "quantity":9
    }]
print("=============")
print("Our products")
print("=============")
print("item\t\tprice\t\tquantity")
print("=========================================")
for i in menu:

    print(f"{i["item"]}\t\t{i["price"]}\t\t{i["quantity"]}")

limit = int(input("Enter the no of items required : "))
cart=[]
qnt=[]
pric=[]
pri =0
for i in range(limit):
    cart.append(input("Enter your item : "))
    qnt.append(int(input("Enter your quantity : ")))
    pric.append(int(input("Enter the price listed : ")))
    amt =[i+i for i in pric]
tot_amt=sum(2* i for i in amt)

name=input("Enter your name :")
phno=str(input("Enter your ph no: "))
while True:
    if len(phno) != 10:
       print("wrong format")
       phno=str(input("Enter your ph no: "))
    else:  
        choice = input("Do you want to continue shopping (Y/N): ").lower()
        file=open("mart.txt","w")
        if choice=="n":
            cupn =input("Enter the coupon code if you have one : ")
            if cupn == "SAVE10":
               tot_amt=0
               file.write(f"Albin Mart\n")
               file.write(f"===========\n")
               file.write(f"\nName:{name}\n")
               file.write(f"Phno:{phno}\n-----------------------------------------")
               file.write(f"\nitems\tquantity\tprice\tdiscount\n")
               file.write(f"======\t========\t=======\t========\n")
               for i in range(len(cart)):
                   
                   file.write(f"{cart[i]}\t\t{qnt[i]}\t\t{pric[i]*qnt[i]}\t\t{((pric[i]*qnt[i])-pric[i]*qnt[i]*(10/100))}\n")
                   tot_amt+=((pric[i]*qnt[i])-pric[i]*qnt[i]*(10/100))
               file.write(f"\nGrand total:{tot_amt}")
            elif cupn == "save20":
                tot_amt=0
                file=open("mart.txt","w") 
                file.write(f"Albin Mart\n")
                file.write(f"===========\n")
                file.write(f"\nName:{name}\n")
                file.write(f"\nPhno:{phno}\n")
                file.write(f"\nitems\tquantity\tprice\tdiscount\n")
                file.write(f"======\t========\t======\t=========\n")
                for i in range(len(cart)):
                   file.write(f"{cart[i]}\t\t{qnt[i]}\t\t{pric[i]*qnt[i]}\t\t{((pric[i]*qnt[i])-pric[i]*qnt[i]*(20/100))}\n")
                   tot_amt+=((pric[i]*qnt[i])-pric[i]*qnt[i]*(20/100))
                file.write(f"\nGrand total:{tot_amt}")
                file.close()
                     
            else:
                tot_amt=0
                file=open(f"mart.txt","w")
                file.write(f"Albin Mart\n")
                file.write(f"===========\n\n")
                file.write(f"\nName:{name}\n")
                file.write(f"Phno:{phno}\n")
                file.write(f"\n\nitems\tquantity\tprice\n")
                file.write(f"======\t========\t======\n\n")
                for i in range(len(cart)):
                   file.write(f"{cart[i]}\t\t{qnt[i]}\t\t{(pric[i]*qnt[i])}\n")
                   tot_amt+=(pric[i]*qnt[i])
                file.write(f"Grand total:{tot_amt}")
                file.close()
                      
        else:
            print("=============")
            print("Our products")
            print("=============")
            print("item\t\tprice\t\tquantity")
            print("=========================================")
            for i in menu:
 
                print(f"{i["item"]}\t\t{i["price"]}\t\t{i["quantity"]}")

            limit = int(input("Enter the no of items required : "))
            for i in range(limit):
                cart.append(input("Enter your item : "))
                qnt.append(int(input("Enter your quantity : ")))
                pric.append(int(input("Enter the price listed : ")))
                amt =[i+i for i in pric]
            tot_amt=sum(2*i for i in amt)
            continue

    break
feedback=input("Please rate us:")
print("Thank you visit us again!")





      



      

    


    
        

    