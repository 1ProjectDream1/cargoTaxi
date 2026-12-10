from pathlib import Path
from dbConnect import *
import customtkinter as ctk


BASE_DIR = Path(__file__).resolve().parent

configDB = BASE_DIR / "config.conf" / "dbConfig.conf"

class Main:
    def __init__(self):


        self.localDb = None

        self.localDbParm = "database"
        self.dbName = ""
        self.dbUser = ""
        self.dbPassword = ""
        self.dbHost = ""
        self.dbPort = ""

        self.readConfigDB()
        self.localDb = ConnectionCT(self.dbName, self.dbUser, self.dbPassword, self.dbHost, self.dbPort)
        if self.localDb is None:
            raise RuntimeError("Cannot connect to database")

    app = ctk.CTk()
    app.title("Диспетчерская грузового такси")
    app.geometry("900x600")

    tabview = ctk.CTkTabview(app)
    tabview.pack(padx=20, pady=20, fill="both", expand=True)

    tabview.add("Машины")
    tabview.add("Заявки")
    tabview.add("Подбор")

    app.mainloop()


    def readConfigDB(self):
        fIn = open(configDB, "r", 1)
        cfg = ""

        for line in fIn:
            cfg += line if line[0] == "#" else line
        fIn.close()

        cfg = eval(cfg)
        self.dbName = cfg[self.localDbParm].get("dbname")
        self.dbUser = cfg[self.localDbParm].get("user")
        self.dbPassword = cfg[self.localDbParm].get("password")
        self.dbHost = cfg[self.localDbParm].get("host")
        self.dbPort = cfg[self.localDbParm].get("port")


if "__main__" == __name__:
    main = Main()