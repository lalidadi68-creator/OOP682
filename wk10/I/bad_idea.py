class Machine:
    def pritn(self,document):
        pass
    def scan(self,document):
        pass
    def fax (self,document):
        pass



class LldPrinter (Machine):
    def print(self,document):
        print("p")
    def scan(self,document):
        raise NotImplementedError("this printer canot scan.")
    def tax(self,document):
        raise NotImplementedError("this pritner cannot fax.")