# Gym Management System
# Contribution 3 - Class Cancellation and Duplicate Prevention
# Kenneth Seinshin

"""This module manages fitness class information and reservations."""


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

        # Prevent duplicate reservations
        if member_id in self.reservations:
            raise ValueError("Member already has a reservation.")

        # Make sure the class has available spots
        if self.available_spots() <= 0:
            raise ValueError("This class is full.")

        self.reservations.append(member_id)

    def cancel_reservation(self, member_id):
        """Allows a member to cancel their reservation."""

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


if __name__ == "__main__":
    # Create a sample fitness class
    fitness_class = FitnessClass(
        101, "Yoga", "John", "2026-12-10", "10:00 AM", 20
    )

    # Book the class for two members
    fitness_class.book_class(1001)
    fitness_class.book_class(1002)

    print("Before cancellation:")
    print(fitness_class)

    # Cancel the reservation for one member
    fitness_class.cancel_reservation(1001)

    print("\nAfter cancellation:")
    print(fitness_class)
