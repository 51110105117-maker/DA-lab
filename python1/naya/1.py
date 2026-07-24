class bank:
    def __init__(self,name,adhar,acc_no,amt=1000):
        self.name=name
        self.adhar=adhar
        self.acc_no=acc_no
        self.amt=amt
        self.tran=[]

    def detail(self):
        print('----------------------------------------------------')
        print('            pnb                                     ')
        print('----------------------------------------------------')
        print('Account no : ', self.acc_no)
        print('holder name ;',self.name)
        print('aadhar ;',self.
        adhar)
        print('balance ;',self.amt)
    
    def credit(self, camt):
        self.amt=self.amt + camt
        print(f'hello {self.name} amount credited rs{camt}')
        print(f'total balance {self.amt}')
        self.tran.append(['cr',camt])

    def debit(self,damt):
        if self.amt<damt:
            print('insufficient balance')
        else:
            self.amt=self.amt - damt
            print(f'hello {self.name} amount debit rs{damt}')
            print(f'total balance {self.amt}')
            self.tran.append(['dr',damt])        

    def passbook(self):
        i=1
        print('-------------------------------------------')
        print('                    passbook                  ')
        print('-------------------------------------------')
        print('s.no                cr/dr                    amouunt   ')
        for a,b in self.tran:
            print(f'{i}                    {a}                      {b}')
            i=i+1
        print('-------------------------------------')
        print(f'total balance                                    {self.amt}') 

    def acc_type(self):
        print('genral account') 



class Saving_account(bank):
    def __init__(self, name, adhar, acc_no, amt=1000, rate = 0.5):
        super().__init__(name, adhar, acc_no, amt)
        self.rate = rate

    def interest(self):
        self.int = self.amt * self.rate
        self.amt = self.amt + self.int
        self.tran.append(['IN', self.int])


    def acc_type(self):
        print('SAVING ACCOUNT')             



acc1=bank('pradeep','1111-1111-1111',1010, 5000)
acc1.detail()
acc1.credit(1000)
acc1.debit(500)
acc1.passbook()
acc1.acc_type()

acc2=Saving_account('pradeep','1111-1111-1111',1010, 5000)
acc2.detail()
acc2.credit(1000)
acc2.debit(500)
acc2.interest()
acc2.passbook()
acc2.acc_type()