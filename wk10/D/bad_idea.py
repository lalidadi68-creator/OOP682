
class app:
    def __init__(self):
        self.database = MySQLDatabase()
    def save_data(self,data):
        self.database.save(data)


class MySQLDatabase:
    def save (self,data):
        print("saving data to MySQL database...")

App = app()
App.save_data("some important data")