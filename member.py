# Gym Management System
# Contribution 1 - Member Management
# Saulo Patel

from datetime import date


class Member:
    """Stores info about a gym member"""

    def __init__(self, member_id, name, membership_plan, start_date, expiration_date):
        """Creates a new member with their membership info"""

        self.member_id = self.check_id(member_id)
        self.name = self.check_text(name, "Name")
        self.membership_plan = self.check_text(membership_plan, "Membership plan")
        self.start_date = self.check_date(start_date)
        self.expiration_date = self.check_date(expiration_date)

        # make sure the expiration date is after the start date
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

        # only change the info that was provided
        new_name = self.name if name is None else self.check_text(name, "Name")

        new_plan = self.membership_plan if membership_plan is None else self.check_text(
            membership_plan, "Membership plan"
        )

        new_start = self.start_date if start_date is None else self.check_date(start_date)

        new_expiration = self.expiration_date if expiration_date is None else self.check_date(
            expiration_date
        )

        # check the dates before saving any changes
        if new_expiration < new_start:
            raise ValueError("Expiration date can't be before start date.")

        self.name = new_name
        self.membership_plan = new_plan
        self.start_date = new_start
        self.expiration_date = new_expiration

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

    # go through list and look for matching ID
    for member in members:
        if member.member_id == member_id:
            return member

    return None


def add_member(members, member_id, name, membership_plan,
               start_date, expiration_date):
    """adds a new member to the list"""

    # prevent members from having the same ID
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

    # only allow changes to these fields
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


if __name__ == "__main__":

    # create empty list to store gym members
    gym_members = []

    # add two example members
    add_member(
        gym_members, 101, "Sam Patel",
        "Monthly", "2026-11-01", "2026-12-01"
    )

    add_member(
        gym_members, 102, "Taylor Johnson",
        "Annual", "2026-10-15", "2027-10-15"
    )

    # display all members
    print("All Members:")

    for member in gym_members:
        print(member)

    # search for a member
    print("\nSearch for Member 101:")
    print(find_member(gym_members, 101))

    # update member info
    print("\nUpdate Member 101:")

    update_member(
        gym_members,
        101,
        name="David Smith",
        membership_plan="Annual"
    )

    print(find_member(gym_members, 101))