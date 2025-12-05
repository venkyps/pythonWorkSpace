import pandas as pd

def generate_insert_statements(table_name, rows):
    statements = []
    for row in rows:
        columns = ", ".join(row.keys())   # take column names from Excel header
        values = ", ".join(f"'{v}'" for v in row.values())
        sql = f"INSERT INTO {table_name} ({columns}) VALUES ({values});"
        statements.append(sql)
    return "\n".join(statements)

# Read Excel file (headers are taken from the first row by default)
df = pd.read_excel("/Users/sgvp/Desktop/venkyPOC/script.xlsx", sheet_name="Sheet1")

# Convert DataFrame rows to list of dictionaries
rows = df.to_dict(orient="records")

# Generate SQL script
script = generate_insert_statements("users", rows)

# Save to text file
with open("insert_statements.sql", "w") as file:
    file.write(script)

print("SQL script has been written to insert_statements.sql")
