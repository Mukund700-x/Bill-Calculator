def get_item():
    name=input("Enter item name: ")
    price=float(input("Enter item price: "))
    quantity=int(input("Enter quantity for item: "))

    return name ,price ,quantity

def ItemTotalCal(price,quantity):
    return price*quantity


def SubTotal(items):
    subtotal=0

    for item in items:
        subtotal +=item[3]

    return subtotal

def GstCal(subtotal,gst_rate):
    gst =(subtotal*gst_rate)/100

    return gst

def Bill(items,subtotal,gst,gst_rate):
    total =subtotal+gst

    print("\n\nBill")
    print("Item\tPrice\tQuantity\tTotal")

    for item in items:
        print(f"{item[0]}\t{item[1]}\t{item[2]}\t{item[3]}")
        
    print(f"\n\nSubtotal: {subtotal:.2f}")

    print(f"GST: {gst:.2f}")
    
    print(f"Grand total: {total:.2f}")

def main():
    items=[]
   

    while True:
        name,price,quantity =get_item()
        
        item_total= ItemTotalCal(price,quantity)

        items.append((name,price,quantity,item_total))

        choice =input("\nDo you want to add more items?(yes/no):")

        if choice.lower()!= "yes":
            break
    
    subtotal = SubTotal(items)
    gst_rate =float(input("\nEnter GST percentage: "))
    
    gst= GstCal(subtotal,gst_rate)

    
    Bill(items,subtotal,gst,gst_rate)
  

main()