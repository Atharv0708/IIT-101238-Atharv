import pandas as pd
import pandasql as ps
emp_df = pd.read_csv("emp_hdr.csv")
print(emp_df)

while True:
    
    sql = input("\nsql> ")
    if sql == "exit":
        break
    result = ps.sqldf(sql, {"emp": emp_df})
    print(result)