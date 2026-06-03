


class account:
    def __init__(self,name="",num=0,balance=0.0):
      self.__holder=name
      self.__accnum=num
      self.__accbal=balance
    def __add__(self,other):
       self.__accbal+=other
       print(other,"credited to",self.__accnum)
    def __sub__(self,other):
        if self.accbal>=other:
           print(other,"debited to",self.__accnum)
        else:
           print("INSUFFICIENT BALANCE")
    def setHolder(self,name):
        self.__holder=name
    def getHolder(self):
       return self.__holder
    def setAccnum(self,num):
       self.__accnum=num
    def getAccnum(self):
       return self.__accnum
    def setAccbal(self,bal):
       self.__accbal=bal
    def getAccbal(self):
       return self.__accbal
acc1=account()
acc1.setAccNum(124523) 
acc1.setAccBal(1500.0)
acc1.setHolder("ASWATHI") 
print(acc1)
acc1+5000
print(acc1)


              
    
       

          
