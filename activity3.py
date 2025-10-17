class India():
    def capital(self):
        print("New Delhi - India")

    def language(self):
        print("Hindi - India")
    def type(self):
        print("India - devoloping couuntry")
class USA:
    def capital(self):
        print("Washington, D.C - USA.")
    def language(self):
        print("Engliish - USA")
    def type(self):
        print("USA - developed couuntry")

obj_India = India()
obj_USA  = USA()

for c in (obj_India, obj_USA):
    c.capital()
    c.language()
    c.type()