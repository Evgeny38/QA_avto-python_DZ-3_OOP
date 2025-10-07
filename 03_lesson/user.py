class User:
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name

    def sayFirstName(self):
        print("моё имя ", self.first_name)

    def sayLastName(self):
        print("моя фамилия ", self.last_name)

    def sayFullName(self):
        print(f"меня зовут {self.first_name} {self.last_name} "
              "- торговец чёрным деревом :) ")


sebas = User("Sebastyan", "Perreyra")

sebas.sayFirstName()
sebas.sayLastName()
sebas.sayFullName()
