import sqlite3

def run_query(sql):
    conn = sqlite3.connect("edtech.db")
    cursor = conn.cursor()

    try:
        if not sql.lower().strip().startswith("select"):
            return {"error": "Only SELECT allowed"}

        cursor.execute(sql)
        columns = [col[0] for col in cursor.description]
        rows = cursor.fetchall()

        result = [dict(zip(columns, row)) for row in rows]
        return result

    except Exception as e:
        return {"error": str(e)}

    finally:
        conn.close()