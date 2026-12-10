# Gym Management System
# Integration - Gym Management Class
# Code - Zhen Yang 
# Comments - Saulo Patel

"""Integrates membership, attendance, and fitness class management."""

import attendance

from member import (
    Member,
    add_member,
    find_member,
    update_member,
    renew_member,
    save_members,
    load_members
)

from fitness_class import (
    FitnessClass,
    save_classes,
    load_classes
)


class Gym:
    """Manages gym members, attendance, and fitness classes."""

    def __init__(self):
        """Initializes the gym and loads existing data."""

        # set the data directory
        self.data_dir = attendance.DATA_FILE.parent

        # set the csv file paths
        self.member_file = self.data_dir / "members.csv"
        self.class_file = self.data_dir / "fitness_classes.csv"

        # load prev saved members
        self.members = load_members(self.member_file)

        # Load prev saved fitness classes
        if self.class_file.exists():
            self.classes = load_classes(self.class_file)
        else:
            self.classes = []

    def save(self):
        """Saves member information and fitness classes."""

        # create the directory if needed
        self.data_dir.mkdir(parents=True, exist_ok=True)

        # save data to csv files
        save_members(self.members, self.member_file)
        save_classes(self.classes, self.class_file)

    # ---------------- Membership Management ----------------

    def add_member(self, member_id, name, membership_plan,
                   start_date, expiration_date):
        """Adds a new member to the gym."""

        # check the member id
        member_id = Member.check_id(member_id)

        if ";" in member_id:
            raise ValueError("Member ID cannot contain semicolons.")

        return add_member(
            self.members,
            member_id,
            name,
            membership_plan,
            start_date,
            expiration_date
        )

    def get_member(self, member_id):
        """Finds a member and raises an error if not found."""

        member = find_member(self.members, member_id)

        # check if the member exists
        if member is None:
            raise LookupError(f"Member ID {member_id} was not found.")

        return member

    def update_member(self, member_id, **changes):
        """Updates an existing member's information."""

        return update_member(self.members, member_id, **changes)

    def renew_member(self, member_id, extra_days, today=None):
        """Renews an existing membership."""

        # extend the membership
        return renew_member(
            self.members, member_id, extra_days, today
        )

    def get_membership_status(self, member_id, today=None):
        """Returns the current membership status."""

        member = self.get_member(member_id)

        return member.get_membership_status(today)

    def require_active_member(self, member_id, today=None):
        """Verifies that a member exists and has an active membership."""

        member = self.get_member(member_id)

        # check if the membership is active
        if not member.is_active(today):
            raise ValueError(
                f"Member {member.member_id} does not have "
                "an active membership."
            )

        return member

    # ---------------- Attendance Management ----------------

    def check_in(self, member_id, today=None):
        """Checks in a member with an active membership."""

        # check membership before entry
        member = self.require_active_member(member_id, today)

        attendance.check_in(member.member_id)

    def check_out(self, member_id):
        """Checks out an existing member."""

        member = self.get_member(member_id)

        attendance.check_out(member.member_id)

    def get_attendance_status(self, member_id):
        """Returns the member's current attendance status."""

        member = self.get_member(member_id)

        return attendance.get_member_status(member.member_id)

    def get_current_occupancy(self):
        """Returns the number of members currently inside the gym."""

        return attendance.get_current_occupancy()

    # ---------------- Fitness Class Management ----------------

    @staticmethod
    def validate_class_id(class_id):
        """Validates and converts a class ID to an integer."""

        # check the id type
        if isinstance(class_id, bool) or not isinstance(
            class_id, (str, int)
        ):
            raise ValueError("Class ID must be a positive integer.")

        # convert the id to an integer
        try:
            class_id = int(class_id)
        except ValueError:
            raise ValueError("Class ID must be a positive integer.")

        # make sure the id is positive
        if class_id <= 0:
            raise ValueError("Class ID must be a positive integer.")

        return class_id

    def add_class(self, class_id, name, instructor,
                  class_date, class_time, capacity):
        """Adds a new fitness class to the gym."""

        class_id = self.validate_class_id(class_id)

        # prevent duplicate class IDs
        for fitness_class in self.classes:
            if fitness_class.class_id == class_id:
                raise ValueError(
                    f"Class ID {class_id} already exists."
                )

        # check the capacity type
        if isinstance(capacity, bool) or not isinstance(capacity, int):
            raise ValueError("Capacity must be a positive integer.")

        # create a new fitness class
        new_class = FitnessClass(
            class_id,
            Member.check_text(name, "Class name"),
            Member.check_text(instructor, "Instructor"),
            Member.check_date(class_date).isoformat(),
            Member.check_text(class_time, "Class time"),
            capacity
        )

        # add the class to the list
        self.classes.append(new_class)

        return new_class

    def get_class(self, class_id):
        """Finds a fitness class using its ID."""

        class_id = self.validate_class_id(class_id)

        # search for the class
        for fitness_class in self.classes:
            if fitness_class.class_id == class_id:
                return fitness_class

        raise LookupError(f"Class ID {class_id} was not found.")

    def book_class(self, member_id, class_id, today=None):
        """Books a fitness class for an active member."""

        # check the member and class
        member = self.require_active_member(member_id, today)
        fitness_class = self.get_class(class_id)

        if ";" in member.member_id:
            raise ValueError("Member ID cannot contain semicolons.")

        # reserve a spot in the class
        fitness_class.book_class(member.member_id)

    def cancel_reservation(self, member_id, class_id):
        """Cancels an existing fitness class reservation."""

        member = self.get_member(member_id)
        fitness_class = self.get_class(class_id)

        # remove the reservation
        fitness_class.cancel_reservation(member.member_id)

    def get_member_reservations(self, member_id):
        """Returns all classes reserved by a member."""

        member = self.get_member(member_id)

        # find all classes booked by the member
        return [
            fitness_class
            for fitness_class in self.classes
            if member.member_id in fitness_class.reservations
        ]

    def __str__(self):
        """Returns a summary of the gym management system."""

        # display gym statistics
        return (
            f"Total Members: {len(self.members)}\n"
            f"Total Fitness Classes: {len(self.classes)}\n"
            f"Current Occupancy: {self.get_current_occupancy()}"
        )
