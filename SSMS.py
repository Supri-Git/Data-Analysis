from sqlalchemy import create_engine

engine = create_engine("mssql+pyodbc://root:SSMS2025@Prasanna\SQLEXPRESS/SSMS?driver=ODBC+Driver+17+for+SQL+Server")


# Create a New Table via Code
# with engine.connect() as conn:
#     result = conn.execute("CREATE TABLE Users(FIRST_NAME CHAR(20) NOT NULL, LAST_NAME CHAR(20), AGE INT, GENDER CHAR(1))")
#     for row in result:
#         print(row)


with engine.connect() as conn:
    result = conn.execute("SELECT * from countries")
    for row in result:
        print(row)