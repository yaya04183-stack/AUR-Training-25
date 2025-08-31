from random import randint
from types import MappingProxyType
class Employee:
    def __init__(self, name, family, manager=None):
      self._name = name
      self._id = randint(1000,9999)
      self._family = family.copy()
      self._manager = manager
      self.salary = 2500
    
    @property
    def id(self) :
      return self._id
      

    @property
    def family(self):
       return MappingProxyType(self._family.copy())
    
    def apply_raise(self, managed_employee: 'Employee', raise_percent: int):
      if managed_employee._manager is self :
            print(f"{boss._name} is actual boss")
            raise_amount = managed_employee.salary * (raise_percent/100)
            managed_employee.salary += raise_amount
            print("The Salary has been increased to ",managed_employee.salary)
      else :
            print(f"{not_boss._name} not the actual boss")    

####Test Code ####
    
boss = Employee('Jane Redmond', {})
name = 'John Smith'
Son_data = MappingProxyType({
    
      'Insured': True,
      'Age': 16
})
Wife_data = MappingProxyType({
    'Insured' : False,
    'Age' : 32

})
family = {
    'Son' : Son_data,
    'Wife' : Wife_data
}
my_employee = Employee(name, family, boss)
not_boss = Employee('Adam Cater', {})

print(id(my_employee.family))
print(id(my_employee._family))
print(my_employee.id)  # it's call the id function and print random number
boss.apply_raise(my_employee,25)
not_boss.apply_raise(my_employee,25)

  