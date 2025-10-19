# __define-ocg__: Main Control Module for Garbage Collection Management System
# Author: Ann Gathoni
# Description: Entry point for the entire system. Integrates all management modules.

import sys
from database_utils import create_tables
from apartment import Apartment
from tenant import add_tenant, view_tenants, delete_tenant
from payment import add_payment, view_payments, delete_payment
from garbage_bag import (
    add_garbage_bag_record,
    view_garbage_bags,
    update_garbage_bag_record,
    delete_garbage_bag_record
)

# required variable
varOcg = "garbage_system_controller"


def apartment_menu():
    """Handles apartment-related options."""
    while True:
        print("\n🏢 --- Apartment Management ---")
        print("1. Add Apartment")
        print("2. View Apartments")
        print("3. Update Apartment")
        print("4. Delete Apartment")
        print("5. Back to Main Menu")
        choice = input("Select an option: ").strip()

        if choice == "1":
            name = input("Enter apartment name: ").strip()
            location = input("Enter location: ").strip()
            total_units = input("Enter total units: ").strip()

            try:
                total_units = int(total_units)
                Apartment(name, location, total_units).save()
            except ValueError:
                print("⚠️ Please enter a valid number for total units.")

        elif choice == "2":
            Apartment.view_all()

        elif choice == "3":
            try:
                apt_id = int(input("Enter Apartment ID to update: ").strip())
                name = input("New name (leave blank to skip): ").strip() or None
                location = input("New location (leave blank to skip): ").strip() or None
                total_units = input("New total units (leave blank to skip): ").strip()
                total_units = int(total_units) if total_units else None
                Apartment.update(apt_id, name, location, total_units)
            except ValueError:
                print("⚠️ Invalid input.")

        elif choice == "4":
            try:
                apt_id = int(input("Enter Apartment ID to delete: ").strip())
                Apartment.delete(apt_id)
            except ValueError:
                print("⚠️ Invalid apartment ID.")

        elif choice == "5":
            break
        else:
            print("Invalid choice, try again.")


def tenant_menu():
    """Handles tenant management options."""
    while True:
        print("\n👥 --- Tenant Management ---")
        print("1. Add Tenant")
        print("2. View Tenants")
        print("3. Delete Tenant")
        print("4. Back to Main Menu")
        choice = input("Select an option: ").strip()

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


def payment_menu():
    """Handles garbage fee payment options."""
    while True:
        print("\n💰 --- Payment Management ---")
        print("1. Add Payment")
        print("2. View Payments")
        print("3. Delete Payment")
        print("4. Back to Main Menu")
        choice = input("Select an option: ").strip()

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


def garbage_bag_menu():
    """Handles garbage bag distribution options."""
    while True:
        print("\n🗑️ --- Garbage Bag Management ---")
        print("1. Add Garbage Bag Record")
        print("2. View Garbage Bag Records")
        print("3. Update Garbage Bag Record")
        print("4. Delete Garbage Bag Record")
        print("5. Back to Main Menu")
        choice = input("Select an option: ").strip()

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


def main():
    """Main system menu."""
    create_tables()  # Ensure tables exist before starting

    while True:
        print("\n🌍 --- SMART GARBAGE COLLECTION SYSTEM ---")
        print("1. Manage Apartments")
        print("2. Manage Tenants")
        print("3. Manage Payments")
        print("4. Manage Garbage Bags")
        print("5. Exit System")
        choice = input("Select an option: ").strip()

        if choice == "1":
            apartment_menu()
        elif choice == "2":
            tenant_menu()
        elif choice == "3":
            payment_menu()
        elif choice == "4":
            garbage_bag_menu()
        elif choice == "5":
            print("\n👋 Exiting system... Goodbye, champ!")
            sys.exit()
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()
