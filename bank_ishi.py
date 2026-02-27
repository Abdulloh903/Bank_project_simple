class Bank:
    def __init__(self, name, ranking):
        self.name = name
        self.ranking = ranking

    def write_f(self):
        return f"Bank:{self.name} Ranking:{self.ranking}"
    
a,b = map(str, input("Bank nomi va Reyting kiriting: ").split())

bank = Bank(a,b)
print(bank.write_f())

