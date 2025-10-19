# __define-ocg__: Tenant Management Module for Garbage Management System
import psycopg2
from database_utils import get_connection

# We'll use this variable for temporary data tracking if needed
varOcg = None  # Example variable required by specification


def add_tenant():
    """
    Prompts user for tenant details and inserts them into the 'tenants' table.
    The tenant must belong to an existing apartment.
    """
    try:
        conn = get_connection()
        cur = conn.cursor()

        print("\n Tenant Registration")
        name = input("Enter tenant's full name: ").strip()
        house_number = input("Enter house number: ").strip()
        phone_number = input("Enter phone number: ").strip()

        # List existing apartments for user selection
        cur.execute("SELECT apartment_id, name FROM apartments;")
        apartments = cur.fetchall()

        if not apartments:
            print("\n No apartments found! Please add an apartment first.")
            return

        print("\nAvailable Apartments:")
        for a in apartments:
            print(f"  {a[0]}. {a[1]}")

        apartment_id = input("Select apartment ID: ").strip()

        # Insert tenant data
        cur.execute("""
            INSERT INTO tenants (name, house_number, phone_number, apartment_id)
            VALUES (%s, %s, %s, %s);
        """, (name, house_number, phone_number, apartment_id))

        conn.commit()
        print(f"Tenant '{name}' added successfully!")

    except Exception as e:
        print(" Error adding tenant:", e)

    finally:
        if conn:
            cur.close()
            conn.close()


def view_tenants():
    """
    Fetches and displays all tenants with their apartment names.
    """
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            SELECT t.tenant_id, t.name, t.house_number, t.phone_number, a.name AS apartment
            FROM tenants t
            JOIN apartments a ON t.apartment_id = a.apartment_id
            ORDER BY t.tenant_id;
        """)
        tenants = cur.fetchall()

        print("\n👥 Registered Tenants:")
        if not tenants:
            print("No tenants found.")
        else:
            for t in tenants:
                print(f"  ID: {t[0]} | Name: {t[1]} | House: {t[2]} | Phone: {t[3]} | Apartment: {t[4]}")

    except Exception as e:
        print(" Error viewing tenants:", e)

    finally:
        if conn:
            cur.close()
            conn.close()


def delete_tenant():
    """
    Deletes a tenant record by tenant ID.
    """
    try:
        conn = get_connection()
        cur = conn.cursor()

        tenant_id = input("Enter Tenant ID to delete: ").strip()

        cur.execute("DELETE FROM tenants WHERE tenant_id = %s;", (tenant_id,))
        conn.commit()

        if cur.rowcount > 0:
            print("✅ Tenant deleted successfully!")
        else:
            print(" No tenant found with that ID.")

    except Exception as e:
        print("⚠️ Error deleting tenant:", e)

    finally:
        if conn:
            cur.close()
            conn.close()


# --- For standalone testing (optional) ---
if __name__ == "__main__":
    while True:
        print("\n--- Tenant Management ---")
        print("1. Add Tenant")
        print("2. View Tenants")
        print("3. Delete Tenant")
        print("4. Exit")
        choice = input("Select an option: ")

        if choice == "1":
            add_tenant()
        elif choice == "2":
            view_tenants()
        elif choice == "3":
            delete_tenant()
        elif choice == "4":
            break
        else:
            print("Invalid choice, try again.")
