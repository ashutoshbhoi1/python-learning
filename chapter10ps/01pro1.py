class programmer:
    company = "microsopt"
    def __init__(self, name, salary, pin_code):
        self.name = name
        self.salary = salary
        self.pincode = pin_code
p = programmer("ashutosh", 120000, 768005)
print(p.name, p.salary, p.pincode, p.company)
