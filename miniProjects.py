import random;
# question 1 to do list :
'''

userList = []

while True :
    print("Here Your TO DO List.")
    Userans = int(input("1.ADD 2.SHOWTASK 3.DELETE 4.EXITS  "))
    if Userans == 1 :
        userTask = input("Enter your task : ")
        userList.append(userTask)
    elif Userans == 2 :
        print(f"Here Yours All Tasks : {userList}")  
    elif Userans == 3 :
        userdelete  = input(f"Which task do you remove : {userList}")
        userList.remove(userdelete)
    else : 
        print("You exits the list Thankyou :) ")
        break          '''


# queston 2 Guess the number  
'''
guesnume = 2 

for i in range(7,1,-1) : 
  userNum = int(input("Guess the number : "))
  if userNum == guesnume : 
     print("Congratulation 🎊 You guest the right number.")
     break
  else :
     print(f"Wrong❌ your remaing attemps {i}")  '''


# Question 3 Contact Book : 
'''
dict = {}

while True :
    print("⭐Contact Book ")
    userans = int(input("1.ADD CONTACT 2.SHOW ALL CONACTS 3.SEARCH CONTACT 4.EXIST : "))
    if userans == 1 :
     user_contact_name =input("Enter the name : ") 
     user_contact_number = input("Enter the number : ")
     dict.update({user_contact_name:user_contact_number})
    elif userans == 2 :
       print(f"Here Yours All Contacts 👉 {dict}")  
    elif userans == 3 :
        user_search = input("Enter the search contact name : ")
        if user_search in dict.keys() :
            print(f"Here Your Search Name : {user_search} Number : {dict[user_search]}")    
        else : print("Contact not found ❌")       

    else :
        print("Thank You :)")
        break'''

# queston 4 marks , grades : 
'''
subjests = ['Maths','Physics','Computer','English','Urdu']
lists = []
sums = 0
total = 500
for i in subjests :
  UserMarks = int(input(f"Enter the {i} marks : "))
  lists.append(UserMarks)
  
for i in lists :
    sums += i   

percentage = (sums / total )*100

print(percentage)

if percentage >= 50 and percentage <= 60 :
    print('Your grade is C ')
elif percentage >= 61 and percentage <= 75:
    print("Your grade is B ")
elif percentage >= 76 and percentage <= 100 : 
    print("Your Grade is A")   
else : print("You fail")     
'''

# question 5  book library :

'''
lists = []

while True :
    Userans = int(input("1.AddBook 2.ShowAllBook 3.SearchByTitle 4.Exits : "))
    if Userans == 1 :
        userauthor = input("Enter the Author name : ")
        usertitle = input("Enter the Book title : ")
        dicts = {
           'author' :userauthor,
           'title'   : usertitle 
               }
        lists.append(dicts)
        print("Add Successfull 😋 ")
    elif Userans == 2 :
        print(f"Here your all books {lists}")    
    elif Userans == 3 :


        user_search = input("Enter the book title : ")    
        found = False
        for book in lists :
            if book['title'] == user_search :
                print(f"Here your details {book['author']}")
                found = True
                break

 
        if found == False :
            print("Book not founds")    



    else :
        print("Thank you :)")
        break    '''

# queston 6 movie rating :
'''

lists = []
highest = 0
found = False
while  True :
    UserAns = int(input("1.AddMovie 2.ShowAllMovie 3.SearchMovie 4.ShowHighestRatedMovie 5.Exits : "))
    if UserAns == 1 :
        usermovie = input("Enter the movie name : ")
        usergenre = input("Enter the genre : ")
        userrate =  int(input("Enter the rating 1/5 : "))
        dicts ={'movie':usermovie,'genre':usergenre,'rating':userrate}
        lists.append(dicts)
        print("Add Succesfully 😋")
    elif UserAns == 2 :
        for i in lists :
            for keys,value in i.items() :
                print(f'{keys} : {value}')
    elif UserAns == 3 :
        Askmovie = input("Enter the movies name : ")
        for i in lists :
           if i['movie'] == Askmovie :
             print(f"Here Your Movie details {i['movie']} , {i['genre']} , {i['rating']}")
             found = True
             break
        if found == False :
            print("Movie not Found")
    elif UserAns == 4 :
        for i in lists :
            if i['rating'] > highest:
                highest = i['rating']
            else:print("Not found")    
            
        if i['rating'] == highest :
             print(f"Here Your highest Rating movie 👉 {i['movie']} Rating : {highest}")  
            
    else:  
        print("ThankYou :)")    
        break'''

#question 7 Words counter :
'''
UserInt = input("Enter the Sentence : ")
splits = UserInt.split()
dicts = {}

for i in splits :
   if  i in dicts :
    dicts[i] +=1
   else :
    dicts[i]=1  

print(dicts)'''

#question 8 dice rolling game : 
'''
def dice():
    r = random.randint(1,6)
    rTu = random.randint(1,6)
    print(r,rTu)
      
while True :
    userAns = input("roll the dice? (y/n)")
    if userAns == 'y':
        dice()
    elif userAns == 'n':
        print('Thankyou')
        break
    else : print('invalid answer')         '''


#Question 9 Bill management :
'''

items = [
    {"name": "Apple", "category": "Fruits", "price": 300, "stock": 40},
    {"name": "Banana", "category": "Fruits", "price": 120, "stock": 60},
    {"name": "Mango", "category": "Fruits", "price": 500, "stock": 30},
    
    {"name": "Shirt", "category": "Clothes", "price": 1500, "stock": 15},
    {"name": "Jeans", "category": "Clothes", "price": 2200, "stock": 10},
    {"name": "Jacket", "category": "Clothes", "price": 3500, "stock": 7},
    
    {"name": "Milk", "category": "Grocery", "price": 220, "stock": 25},
    {"name": "Bread", "category": "Grocery", "price": 100, "stock": 20},
    {"name": "Eggs", "category": "Grocery", "price": 300, "stock": 12},
    
    {"name": "Chips", "category": "Snacks", "price": 60, "stock": 50},
    {"name": "Chocolate", "category": "Snacks", "price": 150, "stock": 40},
    {"name": "Biscuits", "category": "Snacks", "price": 80, "stock": 35},
    
    {"name": "Soap", "category": "Cosmetics", "price": 120, "stock": 30},
    {"name": "Shampoo", "category": "Cosmetics", "price": 450, "stock": 18},
    {"name": "Perfume", "category": "Cosmetics", "price": 2500, "stock": 6}
]
usertotoalBill = []
found = False
sumprice = 0
sumname =[]

while True :
    userAns = int(input("1.ShowItems 2.BuyItems 3.Bill 4.Exits :> "))
    if userAns == 1:
        for i in items:
            print(f"Items: {i['name']} , Price: {i['price']}")   
    elif userAns == 2 :
        useritem = input("Enter the item name : ") 
        userQuentity = int(input("Enter the quentity : "))
        total = 0
        for i in items :
            if useritem == i['name']:
               total = userQuentity * i['price']
               userbill = {'yourproduct':useritem, 'quentity':userQuentity, 'totalBill':total}
               usertotoalBill.append(userbill)
               print("Order Successfull")
               found = True
               break
        if found == False  : print("Product not found")   
    elif userAns == 3 :
        for i in usertotoalBill :
           sumprice += i['totalBill']
           sumname.append(i['yourproduct'])
        print(f"Your products : {sumname} , total = {sumprice}")
    else : 
        print("Thankyou :)")
        break'''

#Question 10 : Quiz test : 
'''
score = 0
question = [
    {
        'q':'What is the Capital of Pakistan',
        'option' : ['karachi','lahore','islambad','punjab'],
        'ans':3
    },
       {
        'q':'Who made pakistan',
        'option' : ['Gandhi','QuaideAzam ','elon musk','billgates'],
        'ans':2
    },
       {
        'q':'How many province in pakistan',
        'option' : ['2','3','4','5'],
        'ans':5
    }
]


for i in question :
    userAns = int(input(f"Q:{i['q']} \n options : {i['option']} : "))
    if userAns == i['ans']  :
        score +=1
    else : print ("Wrong Answer")        

print(f"Total Questions {len(question)} Answer : {score}") '''


# question 11 bank account simulators :
'''
bank_account =[
    {
  'acc_no': 101,
  'name': 'Ali',
  'balance': 5000
}
]
found = False
while True :
    UserAns = int(input("1.CreateAccount 2.Deposite 3.Withdraw 4.Checkbalance 5.TransferMoney 6.Exit : "))
    if UserAns == 1 :
        username = input("Enter the Name: ")
        useracc_no = int(input("Enter the Accoun number: "))
        user_balance = int(input("Enter the Balance: "))
        my_account ={'name':username,'account_no':useracc_no,'balance':user_balance}
        print("Your Account is created :)")
    elif UserAns == 2 :
        user_depo = int(input("Enter the deposit Amount : ")) 
        my_account['balance'] = user_depo + my_account['balance']
    elif UserAns == 3 :
        userWithdraw = int(input("Enter the Withdraw Amount : "))   
        if my_account['balance'] < userWithdraw :
            print("You Cant Withdraw Bcz You have enough money :(") 
        else :
            my_account['balance'] -= userWithdraw 
            print("Withdraw Successfull")    
    elif UserAns ==4 :
        print(f"Here Your balance {my_account['balance']}")
    elif UserAns == 5 :
       user_second_acc_ = int(input("Enter the Acc number : "))
       for i in bank_account :
         if user_second_acc_ == i['acc_no'] :
            transactionAmm = int(input("Enter the transaction Amount : "))
            my_account['balance'] -= transactionAmm 
            i['balance'] += transactionAmm
            print("Your tansaction Amount successfull transac.")
            print(bank_account)
            found = True
            break
       if found == False :
            print("Acc not found") 
    else :
        print("Thankyou :)")      
        break'''


# question 12 cafe management : 

dicts = {
    'pizza' : 40,
    'pasta' : 50,
    'burgur' : 60,
    'coffee' :80,
}
total =0
UserAns = input(f'Enter the first order {*dicts.keys()} , Price : {*dicts.values()} : ')
if UserAns in dicts :
    total += dicts[UserAns]
    print(f"Order of {UserAns} has been added :)")
    UserAnsSec = input("Do you want to order somthing else : Yes or No : ").lower()
    if UserAnsSec == 'yes':
        UserAnsThir = input("Enter the second order : ")
        if UserAns in dicts :
            total +=dicts[UserAnsThir]
            print(f"Here Your total Bill :  {total} Thankyou")
    else : print(f"Here Your total Bill : {total} Thankyou")    
    
else : print(f"{UserAns} Item not available")