"""
this file records how many garbage bags each tenants receives for a month
view all records with tenant names
update and delete a record if needed
"""
# __define-ocg__: Garbage Bag Distribution Module for Garbage Management System
import psycopg2
from database_utils import get_connection

# Variable required by specification
varOcg = "garbage_bag_tracker"


def add_garbage_bag_record():
    """
    Adds a new record of garbage bags issued to a tenant for a specific month.
    """
    try:
        conn = get_connection()
        cur = conn.cursor()

        print("\n🗑️ Record Garbage Bag Distribution")

        # Show available tenants to help user pick one
        cur.execute("SELECT tenant_id, name FROM tenants ORDER BY tenant_id;")
        tenants = cur.fetchall()

        if not tenants:
            print("⚠️ No tenants found! Please add tenants first.")
            return

        print("\nAvailable Tenants:")
        for t in tenants:
            print(f"  {t[0]}. {t[1]}")

        tenant_id = input("\nEnter Tenant ID: ").strip()
        month = input("Enter Month (e.g., October 2025): ").strip()
        number_of_bags = int(input("Enter Number of Bags Issued: ").strip())

        cur.execute("""
            INSERT INTO garbage_bags (tenant_id, month, number_of_bags)
            VALUES (%s, %s, %s);
        """, (tenant_id, month, number_of_bags))

        conn.commit()
        print("✅ Garbage bag record added successfully!")

    except Exception as e:
        print("⚠️ Error adding garbage bag record:", e)

    finally:
        if conn:
            cur.close()
            conn.close()


def view_garbage_bags():
    """
    Displays all garbage bag records with tenant names.
    """
    try:
        conn = get_connection()
        cur = conn.cursor()

        cur.execute("""
            SELECT gb.bag_id, t.name, gb.month, gb.number_of_bags
            FROM garbage_bags gb
            JOIN tenants t ON gb.tenant_id = t.tenant_id
            ORDER BY gb.bag_id;
        """)
        records = cur.fetchall()

        print("\n🗑️ Garbage Bag Distribution Records:")
        if not records:
            print("No garbage bag records found.")
        else:
            for r in records:
                print(f"  ID: {r[0]} | Tenant: {r[1]} | Month: {r[2]} | Bags: {r[3]}")

    except Exception as e:
        print("⚠️ Error viewing garbage bags:", e)

    finally:
        if conn:
            cur.close()
            conn.close()


def update_garbage_bag_record():
    """
    Updates the number of garbage bags for a record.
    """
    try:
        conn = get_connection()
        cur = conn.cursor()

        bag_id = input("\nEnter Garbage Bag Record ID to update: ").strip()
        new_bag_count = int(input("Enter new number of bags: ").strip())

        cur.execute("""
            UPDATE garbage_bags
            SET number_of_bags = %s
            WHERE bag_id = %s;
        """, (new_bag_count, bag_id))

        conn.commit()

        if cur.rowcount > 0:
            print("✅ Garbage bag record updated successfully!")
        else:
            print("⚠️ No record found with that ID.")

    except Exception as e:
        print("⚠️ Error updating garbage bag record:", e)

    finally:
        if conn:
            cur.close()
            conn.close()


def delete_garbage_bag_record():
    """
    Deletes a garbage bag record by ID.
    """
    try:
        conn = get_connection()
        cur = conn.cursor()

        bag_id = input("\nEnter Garbage Bag Record ID to delete: ").strip()

        cur.execute("DELETE FROM garbage_bags WHERE bag_id = %s;", (bag_id,))
        conn.commit()

        if cur.rowcount > 0:
            print("🗑️ Garbage bag record deleted successfully!")
        else:
            print("⚠️ No record found with that ID.")

    except Exception as e:
        print("⚠️ Error deleting garbage bag record:", e)

    finally:
        if conn:
            cur.close()
            conn.close()


# --- For standalone testing (optional) ---
if __name__ == "__main__":
    while True:
        print("\n--- Garbage Bag Management ---")
        print("1. Add Garbage Bag Record")
        print("2. View Garbage Bag Records")
        print("3. Update Garbage Bag Record")
        print("4. Delete Garbage Bag Record")
        print("5. Exit")
        choice = input("Select an option: ")

        if choice == "1":
            add_garbage_bag_record()
        elif choice == "2":
            view_garbage_bags()
        elif choice == "3":
            update_garbage_bag_record()
        elif choice == "4":
            delete_garbage_bag_record()
        elif choice == "5":
            break
        else:
            print("Invalid choice, try again.")
