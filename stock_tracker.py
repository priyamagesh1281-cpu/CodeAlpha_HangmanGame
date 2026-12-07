stock_prices ={
    "APPL":180,
    "TSLA":250,
    "GOOGL":150
}
total_investment =0
print("Welcome to stock Portfolio Trackers!")
number = int(input("How many stocks do you want to enter?"))
for i in range(number):
    stock_name = input("Enter stock name(AAPL/TSLA/GOOGL):").upper()
    if stock_name in stock_prices:
        quantity=int(input("Enter quantity:"))
        investment=stock_prices[stock_name] * quantity
        total_investment +=investment
        print("investment:",investment)
    else:
        print("stock not available!")
print("-----------------------")
print("Total Investment:",total_investment)
print("-----------------------")            
                     