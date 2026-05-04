#Helper Functions

import matplotlib.pyplot as plt

from os import system, name

# Function to Clear the Screen
def clear_screen():
    if name == "nt": # User is running Windows
        _ = system('cls')
    else: # User is running Linux or Mac
        _ = system('clear')

# Function to sort the stock list (alphabetical)
def sortStocks(stock_list):
    ## Sort the stock list
    stock_list.sort(key=lambda s: s.symbol)


# Function to sort the daily stock data (oldest to newest) for all stocks
def sortDailyData(stock_list):
    for stock in stock_list:
        for i in range(len(stock.DataList)):
            for j in range(i + 1, len(stock.DataList)):
                if stock.DataList[i].date > stock.DataList[j].date:
                    stock.DataList[i], stock.DataList[j] = stock.DataList[j], stock.DataList[i]

# Function to create stock chart
def display_stock_chart(stock_list,symbol):
    for stock in stock_list:
        if stock.symbol == symbol:
            if len(stock.DataList) == 0:
                print("No data to chart.")
                return
            dates = [d.date for d in stock.DataList]
            prices = [d.close for d in stock.DataList]
            plt.plot(dates, prices)
            plt.title(stock.name)
            plt.xlabel("Date")
            plt.ylabel("Price")
            plt.show()