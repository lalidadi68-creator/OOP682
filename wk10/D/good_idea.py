from abc import ABC ,abstractmethod

class Database(ABC):
    @abstractmethod
    def cave(self,data):
        pass

class MySQLDatabase(Database):
    def save(self,data):
        print("saving data to mysql database...")

class PostgreSQLDatabase(Database):
    def save (self,data):
        print("saving data to PostgreSQL database...")

class app:
    def __init__(self,database:Database):
        self.database = database

    def save_data(self,data):
        self.database.save(data)
        
