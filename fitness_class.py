# Gym Management System
# Contribution 4 - CSV Saving and Loading
# Kenneth Seinshin
# Integration Update: Member ID Consistency by Zhen Yang

"""This module manages fitness class information and reservations."""

import csv
from member import Member


class FitnessClass:
    """Represents a fitness class offered by the gym."""

    def __init__(self, class_id, name, instructor, class_date,
                 class_time, capacity):
        """Initializes a fitness class with its information."""

        # Make sure the class capacity is valid
        if capacity <= 0:
            raise ValueError("Class capacity must be greater than zero.")

        self.class_id = class_id
        self.name = name
        self.instructor = instructor
        self.class_date = class_date
        self.class_time = class_time
        self.capacity = capacity
        self.reservations = []

    def available_spots(self):
        """Returns the number of available spots in the class."""

        return self.capacity - len(self.reservations)

    def book_class(self, member_id):
        """Allows a member to reserve a spot in the class."""

        # Validate and convert member ID to a string
        member_id = Member.check_id(member_id)

        # Prevent duplicate reservations
        if member_id in self.reservations:
            raise ValueError("Member already has a reservation.")

        # Make sure the class has available spots
        if self.available_spots() <= 0:
            raise ValueError("This class is full.")

        self.reservations.append(member_id)

    def cancel_reservation(self, member_id):
        """Allows a member to cancel their reservation."""

        # Validate and convert member ID to a string
        member_id = Member.check_id(member_id)

        # Make sure the member has an existing reservation
        if member_id not in self.reservations:
            raise ValueError("Member does not have a reservation.")

        self.reservations.remove(member_id)

    def __str__(self):
        """Returns the fitness class information as a string."""

        return (f"Class ID: {self.class_id}\n"
                f"Class Name: {self.name}\n"
                f"Instructor: {self.instructor}\n"
                f"Date: {self.class_date}\n"
                f"Time: {self.class_time}\n"
                f"Capacity: {self.capacity}\n"
                f"Reservations: {len(self.reservations)}\n"
                f"Available Spots: {self.available_spots()}")


def save_classes(classes, filename):
    """Saves fitness classes and reservations to a CSV file."""

    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        # Write the column names
        writer.writerow(["class_id", "name", "instructor",
                         "class_date", "class_time", "capacity",
                         "reservations"])

        # Save each fitness class
        for fitness_class in classes:
            reservations = ";".join(
                str(member_id)
                for member_id in fitness_class.reservations
            )

            writer.writerow([
                fitness_class.class_id,
                fitness_class.name,
                fitness_class.instructor,
                fitness_class.class_date,
                fitness_class.class_time,
                fitness_class.capacity,
                reservations
            ])


def load_classes(filename):
    """Loads fitness classes and reservations from a CSV file."""

    classes = []

    try:
        with open(filename, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            # Create a fitness class from each row
            for row in reader:
                fitness_class = FitnessClass(
                    int(row["class_id"]),
                    row["name"],
                    row["instructor"],
                    row["class_date"],
                    row["class_time"],
                    int(row["capacity"])
                )

                # Restore existing reservations as string IDs
                if row["reservations"]:
                    for member_id in row["reservations"].split(";"):
                        fitness_class.book_class(member_id)

                classes.append(fitness_class)

    except FileNotFoundError:
        print("Fitness class file was not found.")

    return classes


if __name__ == "__main__":
    # Create a sample fitness class
    fitness_class = FitnessClass(
        101, "Yoga", "John", "2026-12-10", "10:00 AM", 20
    )

    # Book the class for two members
    fitness_class.book_class(1001)
    fitness_class.book_class(1002)

    # Save the fitness class to a CSV file
    classes = [fitness_class]
    save_classes(classes, "fitness_classes.csv")

    print("Fitness classes saved successfully.")

    # Load the saved fitness class
    loaded_classes = load_classes("fitness_classes.csv")

    print("\nLoaded fitness classes:")

    for fitness_class in loaded_classes:
        print(fitness_class)
