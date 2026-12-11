class India:
    def capital(self):
        print("New Dehli is the capital of India.")

    def language(self):
        print("Hindi is the most widely spoken language of India.")

    def type(self):
        print("India is a developing country.")

class  USA:
    def capital(self):
        print("Washington, D.C. is the capital of USA.")

    def language(self):
        print("English is the primary language of USA.")

    def type(self):
        print("USA is a develop country.")

obj_ind = India()
obg_usa = USA()

for country in (obj_ind, obg_usa):
    country.capital()
    country.language()
    country.type()