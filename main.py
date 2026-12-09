from pathlib import Path
import psycopg2

BASE_DIR = Path(__file__).resolve().parent

configDB = BASE_DIR / "config.conf" / "dbConfig.conf"

class Main:
    def __init__(self):
        self.localDb = None

        self.localDbParm = "psycopg2.connect"
        self.dbName = ""
        self.dbUser = ""
        self.dbPassword = ""
        self.dbHost = ""
        self.dbPort = ""

        self.readConfigDB()
        self.dbConnecting()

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

    def dbConnecting(self):
        try:
            self.localDb = psycopg2.connect(
                dbname = self.dbName,
                user = self.dbUser,
                password = self.dbPassword,
                host = self.dbHost,
                port = self.dbPort)
            print("Connected to database %s" % self.dbName)
        except Exception as e:
            print("Cannot connect to database %s" % self.dbName)


if "__main__" == __name__:
    main = Main()