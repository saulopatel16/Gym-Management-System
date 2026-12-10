
# Gym Management System
# Integration - Interactive User Interface
# Zhen Yang

"""Provides administrator and member menus for the gym system."""

from IPython.display import Image, display, clear_output

from gym import Gym
from attendance_analysis import get_attendance_summary
from attendance_visualization import create_daily_attendance_chart


MAIN_OPTIONS = [
    "1. Administrator",
    "2. Member",
    "0. Exit"
]

ADMIN_OPTIONS = [
    "1. Add Member",
    "2. View All Members",
    "3. Search Member",
    "4. Update Member",
    "5. Renew Membership",
    "6. Add Fitness Class",
    "7. View Fitness Classes",
    "8. Attendance Report",
    "9. Attendance Chart",
    "0. Back"
]

MEMBER_OPTIONS = [
    "1. Membership Status",
    "2. Check In",
    "3. Check Out",
    "4. Current Occupancy",
    "5. View Fitness Classes",
    "6. Book a Class",
    "7. Cancel Reservation",
    "8. My Reservations",
    "0. Back"
]


def show_menu(title, options, welcome=None):
    """Clears previous output and displays a clean menu."""

    clear_output(wait=True)

    print("=" * 50)
    print(title.center(50))
    print("=" * 50)

    if welcome:
        print(welcome)
        print()

    for option in options:
        print(option)

    print("=" * 50)


def show_members(gym):
    """Displays all registered gym members."""

    if not gym.members:
        print("No members found.")
        return

    print("=== All Members ===")

    for member in gym.members:
        print(member)
        print("Status:", member.get_membership_status())
        print("-" * 50)


def show_classes(classes):
    """Displays fitness classes and available spots."""

    if not classes:
        print("No fitness classes found.")
        return

    print("=== Fitness Classes ===")

    for fitness_class in classes:
        print(fitness_class)
        print("-" * 50)


def show_attendance_report():
    """Displays attendance statistics calculated using Pandas."""

    summary = get_attendance_summary()

    print("=== Attendance Report ===")
    print("Total Check-ins:", summary["total_checkins"])
    print("Total Check-outs:", summary["total_checkouts"])
    print("Unique Members:", summary["unique_members"])
    print("Current Occupancy:", summary["current_occupancy"])

    print("\n=== Daily Check-ins ===")

    if not summary["daily_checkins"]:
        print("No attendance records found.")

    for date, count in summary["daily_checkins"].items():
        print(f"{date}: {count}")


def show_attendance_chart():
    """Generates and displays the Matplotlib attendance chart."""

    chart_path = create_daily_attendance_chart()

    if chart_path is not None:
        display(Image(filename=str(chart_path), width=650))


def admin_menu(gym):
    """Provides administrator operations."""

    show_menu("ADMINISTRATOR MENU", ADMIN_OPTIONS)

    while True:

        choice = input("Select an option: ").strip()

        if choice == "0":
            return

        # Refresh the menu before displaying a new result
        show_menu("ADMINISTRATOR MENU", ADMIN_OPTIONS)

        print("\n=== Operation Result ===\n")

        try:
            if choice == "1":
                member_id = input("Member ID: ")
                name = input("Name: ")
                plan = input("Membership plan: ")
                start = input("Start date (YYYY-MM-DD): ")
                expiration = input("Expiration date (YYYY-MM-DD): ")

                gym.add_member(
                    member_id, name, plan, start, expiration
                )

                gym.save()
                print("Member added successfully.")

            elif choice == "2":
                show_members(gym)

            elif choice == "3":
                member_id = input("Member ID: ")
                member = gym.get_member(member_id)

                print(member)
                print("Status:", member.get_membership_status())
                print("Remaining days:", member.calculate_remaining_days())

            elif choice == "4":
                member_id = input("Member ID: ")
                member = gym.get_member(member_id)

                print(member)
                print("Leave a field blank to keep its current value.")

                name = input("New name: ").strip()
                plan = input("New membership plan: ").strip()
                start = input("New start date (YYYY-MM-DD): ").strip()
                expiration = input("New expiration date (YYYY-MM-DD): ").strip()

                gym.update_member(
                    member_id,
                    name=name or None,
                    membership_plan=plan or None,
                    start_date=start or None,
                    expiration_date=expiration or None
                )

                gym.save()
                print("Member updated successfully.")

            elif choice == "5":
                member_id = input("Member ID: ")
                days = int(input("Renewal days: "))

                member = gym.renew_member(member_id, days)

                gym.save()
                print("Membership renewed successfully.")
                print("New expiration date:", member.expiration_date)

            elif choice == "6":
                class_id = input("Class ID: ")
                name = input("Class name: ")
                instructor = input("Instructor: ")
                class_date = input("Class date (YYYY-MM-DD): ")
                class_time = input("Class time: ")
                capacity = int(input("Capacity: "))

                gym.add_class(
                    class_id, name, instructor,
                    class_date, class_time, capacity
                )

                gym.save()
                print("Fitness class added successfully.")

            elif choice == "7":
                show_classes(gym.classes)

            elif choice == "8":
                show_attendance_report()

            elif choice == "9":
                show_attendance_chart()

            else:
                print("Invalid option. Please try again.")

        except (ValueError, LookupError, OSError) as error:
            print(f"Error: {error}")


def member_menu(gym, member_id):
    """Provides operations for the selected gym member."""

    member = gym.get_member(member_id)
    member_id = member.member_id

    welcome = f"Welcome, {member.name}!"

    show_menu("MEMBER MENU", MEMBER_OPTIONS, welcome)

    while True:

        choice = input("Select an option: ").strip()

        if choice == "0":
            return

        # Refresh the menu before displaying a new result
        show_menu("MEMBER MENU", MEMBER_OPTIONS, welcome)

        print("\n=== Operation Result ===\n")

        try:
            if choice == "1":
                print("=== Membership Information ===")
                print(member)
                print("Status:", member.get_membership_status())
                print("Remaining days:", member.calculate_remaining_days())
                print("Attendance status:", gym.get_attendance_status(member_id))

            elif choice == "2":
                gym.check_in(member_id)

            elif choice == "3":
                gym.check_out(member_id)

            elif choice == "4":
                print("Current occupancy:", gym.get_current_occupancy())

            elif choice == "5":
                show_classes(gym.classes)

            elif choice == "6":
                show_classes(gym.classes)

                if gym.classes:
                    class_id = input("Enter class ID: ")

                    gym.book_class(member_id, class_id)
                    gym.save()

                    print("Class booked successfully.")

            elif choice == "7":
                reservations = gym.get_member_reservations(member_id)
                show_classes(reservations)

                if reservations:
                    class_id = input("Enter class ID to cancel: ")

                    gym.cancel_reservation(member_id, class_id)
                    gym.save()

                    print("Reservation cancelled successfully.")

            elif choice == "8":
                reservations = gym.get_member_reservations(member_id)
                show_classes(reservations)

            else:
                print("Invalid option. Please try again.")

        except (ValueError, LookupError, OSError) as error:
            print(f"Error: {error}")


def run_gym():
    """Starts the interactive gym management system."""

    gym = Gym()

    show_menu("GYM MANAGEMENT SYSTEM", MAIN_OPTIONS)

    while True:

        choice = input("Select your role: ").strip()

        try:
            if choice == "1":
                admin_menu(gym)

                show_menu("GYM MANAGEMENT SYSTEM", MAIN_OPTIONS)

            elif choice == "2":
                show_menu("GYM MANAGEMENT SYSTEM", MAIN_OPTIONS)

                member_id = input("Enter your member ID: ")
                member_menu(gym, member_id)

                show_menu("GYM MANAGEMENT SYSTEM", MAIN_OPTIONS)

            elif choice == "0":
                gym.save()

                clear_output(wait=True)

                print("=" * 50)
                print("GYM MANAGEMENT SYSTEM".center(50))
                print("=" * 50)
                print("Data saved successfully.")
                print("Thank you for using Gym Management System!")

                break

            else:
                show_menu("GYM MANAGEMENT SYSTEM", MAIN_OPTIONS)
                print("\nInvalid option. Please try again.")

        except (ValueError, LookupError, OSError) as error:
            show_menu("GYM MANAGEMENT SYSTEM", MAIN_OPTIONS)
            print(f"\nError: {error}")
