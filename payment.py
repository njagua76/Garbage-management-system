# add a new payment
#view all payments
#delete or update payment if needed
# __define-ocg__: Payment Management Module for Garbage Management System
import psycopg2
from database_utils import get_connection

# We'll use this variable to track something temporarily if needed
varOcg = "garbage_fee_tracker"


def add_payment():
    """
    Adds a new garbage fee payment for a tenant.
    - Prompts user for tenant ID, payment amount, and date.
    - Inserts record into the 'payments' table.
    """
    try:
        conn = get_connection()
        cur = conn.cursor()

        print("\n🧾 Record a Garbage Fee Payment")

        # List existing tenants to help user pick one
        cur.execute("SELECT tenant_id, name FROM tenants ORDER BY tenant_id;")
        tenants = cur.fetchall()

        if not tenants:
            print("⚠️ No tenants found! Please add a tenant first.")
            return

        print("\nAvailable Tenants:")
        for t in tenants:
            print(f"  {t[0]}. {t[1]}")

        tenant_id = input("\nEnter Tenant ID: ").strip()
        amount = float(input("Enter payment amount (Ksh): ").strip())
        payment_date = input("Enter payment date (YYYY-MM-DD): ").strip()

        # Insert into payments table
        cur.execute("""
            INSERT INTO payments (tenant_id, amount, payment_date)
            VALUES (%s, %s, %s);
        """, (tenant_id, amount, payment_date))

        conn.commit()
        print("✅ Payment recorded successfully!")

    except Exception as e:
        print("⚠️ Error adding payment:", e)

    finally:
        if conn:
            cur.close()
            conn.close()


def view_payments():
    """
    Displays all garbage fee payments with tenant names.
    """
    try:
        conn = get_connection()
        cur = conn.cursor()

        cur.execute("""
            SELECT p.payment_id, t.name, p.amount, p.payment_date
            FROM payments p
            JOIN tenants t ON p.tenant_id = t.tenant_id
            ORDER BY p.payment_id;
        """)
        payments = cur.fetchall()

        print("\n💵 Garbage Fee Payments:")
        if not payments:
            print("No payments found.")
        else:
            for p in payments:
                print(f"  ID: {p[0]} | Tenant: {p[1]} | Amount: {p[2]} | Date: {p[3]}")

    except Exception as e:
        print("⚠️ Error viewing payments:", e)

    finally:
        if conn:
            cur.close()
            conn.close()


def delete_payment():
    """
    Deletes a payment by payment ID.
    """
    try:
        conn = get_connection()
        cur = conn.cursor()

        payment_id = input("Enter Payment ID to delete: ").strip()

        cur.execute("DELETE FROM payments WHERE payment_id = %s;", (payment_id,))
        conn.commit()

        if cur.rowcount > 0:
            print("🗑️ Payment deleted successfully!")
        else:
            print("⚠️ No payment found with that ID.")

    except Exception as e:
        print("⚠️ Error deleting payment:", e)

    finally:
        if conn:
            cur.close()
            conn.close()


# --- For standalone testing (optional) ---
if __name__ == "__main__":
    while True:
        print("\n--- Garbage Fee Payment Management ---")
        print("1. Add Payment")
        print("2. View Payments")
        print("3. Delete Payment")
        print("4. Exit")
        choice = input("Select an option: ")

        if choice == "1":
            add_payment()
        elif choice == "2":
            view_payments()
        elif choice == "3":
            delete_payment()
        elif choice == "4":
            break
        else:
            print("Invalid choice, try again.")

