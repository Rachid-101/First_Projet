class Calculator:

    def __init__(self):
        self.historique = []

    def add(self, a, b):
        result = a + b
        self.historique.append(f"{a} + {b} = {result}")
        return result

    def subtract(self, a, b):
        result = a - b
        self.historique.append(f"{a} - {b} = {result}")
        return result

    def multiply(self, a, b):
        result = a * b
        self.historique.append(f"{a} * {b} = {result}")
        return result

    def divide(self, a, b):
        try:
            result = a / b
        except ZeroDivisionError:
            return "Cannot divide by zero!"
        self.historique.append(f"{a} / {b} = {result}")
        return result

    def power(self, a, b):
        result = a ** b
        self.historique.append(f"{a} ** {b} = {result}")
        return result

    def show_historique(self):
        print("=== Historique ===")
        for op in self.historique:
            print(op)

    def __str__(self):
        return "Calculator prête ✅"
    
    def clear_historique(self):
        self.historique = []
        print("Historique effacé 🗑️")

    def run(self):
        print("=== Calculator ===")
        while True:
            print("\n1. Add  2. Subtract  3. Multiply  4. Divide  5. Power  6. Show_Historique  7. Clear_Historique  8. Quit")
            choix = input("Choix: ")
            if choix == "8":
                break
            elif choix == "6":
                self.show_historique()
            elif choix == "7":
                self.clear_historique()
            if choix == "1":
                a = float(input("Nombre 1: "))
                b = float(input("Nombre 2: "))
                print("Résultat:", self.add(a, b))
            elif choix == "2":
                a = float(input("Nombre 1: "))
                b = float(input("Nombre 2: "))
                print("Résultat:", self.subtract(a, b))
            elif choix == "3":
                a = float(input("Nombre 1: "))
                b = float(input("Nombre 2: "))
                print("Résultat:", self.multiply(a, b))
            elif choix == "4":
                a = float(input("Nombre 1: "))
                b = float(input("Nombre 2: "))
                print("Résultat:", self.divide(a, b))
            elif choix == "5":
                a = float(input("Nombre 1: "))
                b = float(input("Nombre 2: "))
                print("Résultat:", self.power(a, b))
calc = Calculator()
calc.run()
