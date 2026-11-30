import psycopg2

conn = psycopg2.connect(
	host="localhost",
	database="bank_db",
	user="postgres",
	password="Manoj@10$",
	port="5432"
)





def transfer(from_id, to_id, amount, simulate_failure=False):

    try:
        with conn:
            with conn.cursor() as cur:

               
                cur.execute(
                    "SELECT balance FROM accounts WHERE id = %s",
                    (from_id,)
                )

                sender = cur.fetchone()

                if sender is None:
                    raise ValueError("Sender not found")

                
                cur.execute(
                    "SELECT id FROM accounts WHERE id = %s",
                    (to_id,)
                )

                receiver = cur.fetchone()

                if receiver is None:
                    raise ValueError("Receiver not found")

               
                if amount <= 0:
                    raise ValueError("Invalid amount")

                if sender[0] < amount:
                    raise ValueError("Insufficient balance")

              
                cur.execute(
                    "UPDATE accounts SET balance = balance - %s WHERE id = %s",
                    (amount, from_id)
                )

                
                if simulate_failure:
                    raise Exception("Simulated failure")

                
                cur.execute(
                    "UPDATE accounts SET balance = balance + %s WHERE id = %s",
                    (amount, to_id)
                )

        return True

    except ValueError:
        return False

    except Exception:
        return False



def show_balances():

    with conn.cursor() as cur:

        cur.execute(
            "SELECT name, balance FROM accounts ORDER BY id"
        )

        rows = cur.fetchall()

        for row in rows:
            print(row[0], int(row[1]))



transfer(1, 2, 2000)

print("After transfer:", end=" ")
show_balances()



transfer(1, 2, 2000, simulate_failure=True)

print("Simulated failure -> rolled back:", end=" ")
show_balances()

result = transfer(1, 2, 20000)

if not result:
    print("Insufficient balance -> Transfer rejected")



conn.close()








