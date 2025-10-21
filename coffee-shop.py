import time
import os

def take_order(order):
    time.sleep(2)
    os.system('cls')
    print("Order received: ", order)

def prepare_coffee(order):
    time.sleep(2)
    print("Preparing ", order, "...")

def serve_coffee(order):
    time.sleep(10)
    os.system('cls')
    print("Your " + order + " is ready! Enjoy!")

def coffee_process(order):
    take_order(order)
    prepare_coffee(order)
    serve_coffee(order)

order = input("What would you like to order?: ")
coffee_process(order)
