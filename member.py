
# Gym Management System
# Contribution 3 - Membership Renewal
# Saulo Patel
# Update - Member CSV Saving and Loading by Zhen Yang

"""This module manages gym members, membership status, renewals,
and CSV data persistence."""

import csv
from pathlib import Path
from datetime import date, timedelta


MEMBER_FIELDS = [
    "member_id",
    "name",
    "membership_plan",
    "start_date",
    "expiration_date"
]


class Member:
    """Stores info about a gym member"""

    def __init__(self, member_id, name, membership_plan, start_date, expiration_date):
        """Creates a new member with their membership info"""

        self.member_id = self.check_id(member_id)
        self.name = self.check_text(name, "Name")
        self.membership_plan = self.check_text(membership_plan, "Membership plan")
        self.start_date = self.check_date(start_date)
        self.expiration_date = self.check_date(expiration_date)

        # Make sure the expiration date is after the start date
        if self.expiration_date < self.start_date:
            raise ValueError("Expiration date cannot be before start date.")

    @staticmethod
    def check_id(member_id):
        """Checks if member ID is valid"""

        if isinstance(member_id, bool) or not isinstance(member_id, (str, int)):
            raise ValueError("Member ID must be a string or integer.")

        member_id = str(member_id).strip()

        if not member_id:
            raise ValueError("Member ID can't be empty.")

        return member_id

    @staticmethod
    def check_text(value, field_name):
        """Checks if a text field is valid"""

        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{field_name} can't be empty.")

        return value.strip()

    @staticmethod
    def check_date(value):
        """Checks and converts membership dates"""

        if isinstance(value, date):
            return value

        if not isinstance(value, str):
            raise ValueError("Date must be in YYYY-MM-DD format.")

        try:
            return date.fromisoformat(value.strip())

        except ValueError:
            raise ValueError("Date must be in YYYY-MM-DD format.")

    def update(self, name=None, membership_plan=None,
               start_date=None, expiration_date=None):
        """Updates existing member info"""

        # Only change the info that was provided
        new_name = self.name if name is None else self.check_text(name, "Name")

        new_plan = self.membership_plan if membership_plan is None else self.check_text(
            membership_plan, "Membership plan"
        )

        new_start = self.start_date if start_date is None else self.check_date(start_date)

        new_expiration = self.expiration_date if expiration_date is None else self.check_date(
            expiration_date
        )

        # Check the dates before saving any changes
        if new_expiration < new_start:
            raise ValueError("Expiration date can't be before start date.")

        self.name = new_name
        self.membership_plan = new_plan
        self.start_date = new_start
        self.expiration_date = new_expiration

        return self

    def get_membership_status(self, today=None):
        """Checks the current membership status"""

        # Use today's date if no date is provided
        if today is None:
            today = date.today()
        else:
            today = self.check_date(today)

        # Check if membership has started or expired
        if today < self.start_date:
            return "Not Started"

        if today > self.expiration_date:
            return "Expired"

        return "Active"

    def is_active(self, today=None):
        """Checks if membership is active"""

        return self.get_membership_status(today) == "Active"

    def calculate_remaining_days(self, today=None):
        """Calculates days remaining before expiration"""

        if today is None:
            today = date.today()
        else:
            today = self.check_date(today)

        # Calculate how many days are left
        days_left = (self.expiration_date - today).days

        # Return 0 if membership already expired
        if days_left < 0:
            return 0

        return days_left

    def renew(self, extra_days, today=None):
        """Extends membership by a number of days"""

        # Make sure renewal days is a positive whole number
        if isinstance(extra_days, bool) or not isinstance(extra_days, int) or extra_days <= 0:
            raise ValueError("Renewal days must be a positive whole number.")

        if today is None:
            today = date.today()
        else:
            today = self.check_date(today)

        # Active memberships extend from expiration date
        # Expired memberships extend from today
        if self.expiration_date >= today:
            renewal_start = self.expiration_date
        else:
            renewal_start = today

        self.expiration_date = renewal_start + timedelta(days=extra_days)

        return self

    def __str__(self):
        """Displays member info"""

        return (
            f"ID: {self.member_id} | "
            f"Name: {self.name} | "
            f"Plan: {self.membership_plan} | "
            f"Start: {self.start_date} | "
            f"Expires: {self.expiration_date}"
        )

    def __eq__(self, other):
        """Compares members using their IDs"""

        if not isinstance(other, Member):
            return NotImplemented

        return self.member_id == other.member_id

    def __hash__(self):
        """Allows members to be used in sets"""

        return hash(self.member_id)


def find_member(members, member_id):
    """Searches for a member using their ID"""

    member_id = Member.check_id(member_id)

    # Go through list and look for matching ID
    for member in members:
        if member.member_id == member_id:
            return member

    return None


def add_member(members, member_id, name, membership_plan,
               start_date, expiration_date):
    """Adds a new member to the list"""

    # Prevent members from having the same ID
    if find_member(members, member_id) is not None:
        raise ValueError(f"Member ID {member_id} already exists.")

    new_member = Member(
        member_id,
        name,
        membership_plan,
        start_date,
        expiration_date
    )

    members.append(new_member)

    return new_member


def update_member(members, member_id, **changes):
    """Finds and updates an existing member"""

    # Only allow changes to these fields
    allowed = {
        "name",
        "membership_plan",
        "start_date",
        "expiration_date"
    }

    unknown = set(changes) - allowed

    if unknown:
        raise ValueError(f"Cannot update: {', '.join(sorted(unknown))}")

    member = find_member(members, member_id)

    if member is None:
        raise LookupError(f"Member ID {member_id} was not found.")

    return member.update(**changes)


def calculate_remaining_days(member, today=None):
    """Calculates remaining days for a member"""

    if not isinstance(member, Member):
        raise TypeError("Must provide a Member object.")

    return member.calculate_remaining_days(today)


def renew_member(members, member_id, extra_days, today=None):
    """Finds a member and renews their membership"""

    member = find_member(members, member_id)

    if member is None:
        raise LookupError(f"Member ID {member_id} was not found.")

    return member.renew(extra_days, today)


def save_members(members, filename):
    """Saves all member information to a CSV file."""

    filename = Path(filename)

    # Create the data directory if it does not exist
    filename.parent.mkdir(parents=True, exist_ok=True)

    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=MEMBER_FIELDS)

        writer.writeheader()

        # Convert each Member object into a CSV record
        for member in members:
            writer.writerow({
                "member_id": member.member_id,
                "name": member.name,
                "membership_plan": member.membership_plan,
                "start_date": member.start_date.isoformat(),
                "expiration_date": member.expiration_date.isoformat()
            })


def load_members(filename):
    """Loads member information from a CSV file."""

    members = []
    filename = Path(filename)

    try:
        with open(filename, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            # Validate the CSV header
            if not reader.fieldnames or not set(MEMBER_FIELDS).issubset(
                reader.fieldnames
            ):
                raise ValueError("Invalid member CSV header.")

            # Recreate Member objects from the saved records
            for row in reader:
                if None in row or any(
                    row.get(field) is None for field in MEMBER_FIELDS
                ):
                    raise ValueError("Invalid member CSV record.")

                add_member(
                    members,
                    row["member_id"],
                    row["name"],
                    row["membership_plan"],
                    row["start_date"],
                    row["expiration_date"]
                )

    except FileNotFoundError:
        # A new system starts with an empty member list
        return []

    return members


if __name__ == "__main__":

    # Create empty list to store gym members
    gym_members = []

    # Add two example members
    add_member(
        gym_members, 101, "Sam Patel",
        "Monthly", "2026-11-01", "2026-12-01"
    )

    add_member(
        gym_members, 102, "Taylor Johnson",
        "Annual", "2026-10-15", "2027-10-15"
    )

    # Display all members
    print("All Members:")

    for member in gym_members:
        print(member)

    # Search for a member
    print("\nSearch for Member 101:")
    print(find_member(gym_members, 101))

    # Update member info
    print("\nUpdate Member 101:")

    update_member(
        gym_members,
        101,
        name="David Smith",
        membership_plan="Annual"
    )

    print(find_member(gym_members, 101))

    # Check membership status and expiration
    print("\nMembership Status:")

    for member in gym_members:
        print(f"\nMember: {member.name}")
        print(f"Status: {member.get_membership_status()}")
        print(f"Active: {member.is_active()}")
        print(f"Days Remaining: {calculate_remaining_days(member)}")

    # Test membership status using different dates
    print("\nMembership Status Examples:")

    member = find_member(gym_members, 101)

    print("Before Start:", member.get_membership_status("2026-10-01"))
    print("During Membership:", member.get_membership_status("2026-11-15"))
    print("After Expiration:", member.get_membership_status("2026-12-15"))

    # Renew membership for 30 more days
    print("\nRenew Member 101:")
    print("Before:", find_member(gym_members, 101))

    renew_member(gym_members, 101, 30, "2026-12-01")

    print("After:", find_member(gym_members, 101))

    # Renew an expired membership
    print("\nRenew Expired Member:")

    expired_member = add_member(
        gym_members, 103, "Jordan Lee",
        "Monthly", "2026-09-01", "2026-09-30"
    )

    renew_member(gym_members, 103, 30, "2026-12-01")

    print(expired_member)
