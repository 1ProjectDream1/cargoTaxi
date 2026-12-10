import psycopg2

def ConnectionCT(dbName, userName, password, host, port):
    try:
        localDB = psycopg2.connect(database=dbName,
                                   user=userName,
                                   password=password,
                                   host=host,
                                   port=port)
        print("Connected to database %s" % dbName)
        return localDB
    except Exception as e:
        print("Cannot connect to database %s" % dbName)
        raise
