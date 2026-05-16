class Bank():
    def __init__(self,n,p,r,t):
        self.n=n
        self.p=p
        self.r=r
        self.t=t
    def info(self):
        print(self.n,self.p)
    def simple(self):
        return (self.p*self.r*self.t)//100
    
