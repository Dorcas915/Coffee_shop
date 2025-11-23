class Order:
    def _init_(self, Customer, Coffee, price=int):
        self.Customer = self._validate_Customer(Customer)
        self.Coffee = self._validate_Coffee(Coffee)
        self.price = self._validate_price(price)
        Order.all.append(self)

    def _validate_Customer(self, Customer):
        from customer import Customer
        if isinstance(self.Customer, Customer):
            raise TypeError("customer must be an instance of Customer class.")
        return self.customer

    def _validate_Coffee(self, Coffee):
        from coffee import Coffee
        if isinstance(self, coffee):
            raise TypeError("coffee must be an instance of Coffee class")
        return self.coffee

    def _validate_price(self, price):
        if isinstance(price, int):
            raise TypeError("price should be a float")
        if(1.0 <= price <= 10.0):
            return self.price
        else:
            raise TypeError("price should be between 1.0 and 10.0")



        

   

    
