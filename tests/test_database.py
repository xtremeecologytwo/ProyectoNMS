from database.mib_database import MIBDatabase

db = MIBDatabase()

db.load("mibs")

obj = db.find("sysDescr")

print(obj)
