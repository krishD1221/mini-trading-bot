import requests
import time
import hmac
import hashlib
from urllib.parse import urlencode
from logging_config import logger
def main():
    symbol=input("Enter symbol(e.g.BTCUSDT):").strip()
    side=input("Enter side(BUY/SELL):").strip().upper()
    order_type=input("Enter type(MARKET/LIMIT):").strip().upper()
    quantity=input("Enter quantity:").strip()
    price=input("Enter price(only for LIMIT):").strip()
    time_f=input("Enter time force:").strip().upper()

    #---Validation---
    if side not in ["BUY","SELL"]:
        logger.error("Invalid side")
        return
    
    if order_type not in ["MARKET","LIMIT"]:
        logger.error("Invalid order type")
        return
    if order_type=="LIMIT" and price=="":
        logger.error("Price required for LIMIT")
        return
    
    #---Summary---
    print("\n--- Order Summary ---\n")
    print("Symbol:",symbol)
    print("Side:",side)
    print("Type:",order_type)
    print("Quantity:",quantity)
    print("Price",price if order_type=="LIMIT" else "MARKET")
    print("Timeforce",time_f if order_type=="LIMIT" else "MARKET")
    #Confirmation
    confirm=input("\nConfirm order?(yes/no):").strip().lower()
    if confirm!="yes":
        logger.info("Order Cancelled")
        return

    if confirm=="yes":
        logger.info(f"Place {order_type} Order")
        url="https://testnet.binancefuture.com/fapi/v1/order"

        API_KEY="IdtvH7SpEYnxjxsuG5kQmPCnZBoB04CF7B3JTf9lVn0E2FPaW1KjTLdPeJYgyaYD"
        API_SECRET="ma2aTDHyLNNhWBCla3bEJgFuX1H3xU9kdQ3AJFrBgjgdIXD0yxjkiaYeEdXhpav1"
        params={"symbol":symbol,"side":side,"type":order_type,"quantity":float(quantity),"timestamp":int(time.time()*1000)}
        if order_type=="LIMIT":
            params["price"]=float(price)
            params["timeinforce"]=time_f
            
        query_string=urlencode(params)
        signature=hmac.new(API_SECRET.encode(),query_string.encode(),hashlib.sha256).hexdigest()
        params["signature"]=signature
        print("Query String",query_string)  
        headers={"X-MBX-APIKEY":API_KEY}
        response=requests.post(url,headers=headers,params=params)
        data=response.json()
        print("\n---Order Response--")
        print(data)
        #print(f"Order Id: {data["orderId"]},Symbol: {data["symbol"]},Order Type:{data["type"]},Side:{data["side"]}")
        logger.info(f"{order_type} Order Placed!")

main()