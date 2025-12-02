class Customer:
        def __init__(self,name, phone, spend):
            self.name=name
            self.phone=phone
            self.money_spend=spend
        def __repr__(self):
           return f"<Customer: {self.name}>"

        def __len__(self):
           return len(self.money_spend)
    
        def __getitem__(self):        
           return self.money_spend[1]
    

def Grab_Customer_Info(INFO): #Reciveng customer_one_info as INFO
       try:
           total_spend=Calc_user_spend(INFO.money_spend) #sending  [6800,560,680,231,454,53,213] as money_spend using the name of the data from line 5 inside a try block
       except KeyError:
              print("opps incorrect value provided for the Calc_user_spend() fuction") #checking for value error
       else:
            # magical way to run a code if we did not incounter with error it is   like  telling python to run the else block code if we pass the try block successfuly .
           if total_spend>8000 and INFO.money_spend["Item"]=="Food": 
                 LoyalityMedal(INFO) 
           else:
                print("this cusomer purchased electronics the whole time")
                

def Calc_user_spend(INFO):
     #finding the sum of user spend based on The data we recived from this function on line Grab_Customer_Info(INFO)
     return sum(INFO["Price"]) 



def LoyalityMedal(INFO):
    #   giving a medal to the customer for purchasing many products from the store based on  the calculation we get from a Calc_user_spend(INFO): function on line 28
      print(f"loyality Medal 🥇 is sent to {INFO.name} using {INFO.phone} " )
      



customer_one_data=Customer("Fuad","+251983063071",{"Item": "Food" , "Price" : [
    #  "apple", "mango","banana"
     6800,560,680,231,454,53,213
     ]})


Grab_Customer_Info(customer_one_data) #sending customer_one_data to this functoion Grab_Customer_Info() 

 
     