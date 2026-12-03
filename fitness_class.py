# Gym Management System
# Contribution 1 - Fitness Class Structure
# Kenneth Seinshin

"""This module manages fitness class information and schedules."""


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

    def __str__(self):
        """Returns the fitness class information as a string."""

        return (f"Class ID: {self.class_id}\n"
                f"Class Name: {self.name}\n"
                f"Instructor: {self.instructor}\n"
                f"Date: {self.class_date}\n"
                f"Time: {self.class_time}\n"
                f"Capacity: {self.capacity}")


if __name__ == "__main__":
    # Create a sample fitness class
    fitness_class = FitnessClass(
        101, "Yoga", "John", "2026-12-10", "10:00 AM", 20
    )

    print(fitness_class)