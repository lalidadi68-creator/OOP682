from abc import abstractmethod
class printer:
    @abstractmethod
    def print(self,document):
        pass
class Scaner :
    @abstractmethod
    def scan(self,document):
        pass
class Fax:
    @abstractmethod
    def fax(self,document):
        pass

class OldPrinter(printer):
    def print(self, document):
        print("Printing document...")


class MultiFunctionPrinter(printer,Scaner,Fax):
    def print(self,document):
        print("printing document")
    def scan(self, document):
        print("scanning document")
    def fox (self ,document):
        print("Fixing document")