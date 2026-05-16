from banksimple import Bank
class Newbank(Bank):
    def compound(self):
        amt=self.p(1+(self.r)//100)^self.t
        return amt
