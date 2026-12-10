# Gym Management System
# System Integration Testing
# Zhen Yang

"""Tests the integration of membership, attendance, and reservations."""

import pytest
import attendance

from gym import Gym
from member import Member
from fitness_class import FitnessClass


@pytest.fixture
def gym(tmp_path, monkeypatch):
    """Creates a gym with temporary CSV files for testing."""

    monkeypatch.setattr(
        attendance,
        "DATA_FILE",
        tmp_path / "attendance.csv"
    )

    return Gym()


def test_complete_gym_workflow(gym):
    """Tests the complete gym management workflow."""

    # Add a member
    member = gym.add_member(
        "M001", "Alex", "Annual",
        "2026-12-01", "2027-12-01"
    )

    assert isinstance(member, Member)

    # Check membership status
    assert gym.get_membership_status(
        "M001", "2026-12-10"
    ) == "Active"

    # Check in
    gym.check_in("M001", today="2026-12-10")

    assert gym.get_current_occupancy() == 1
    assert gym.get_attendance_status("M001") == "checked_in"

    # Add a fitness class
    fitness_class = gym.add_class(
        101, "Yoga", "John",
        "2026-12-15", "10:00 AM", 10
    )

    assert isinstance(fitness_class, FitnessClass)

    # Book the class
    gym.book_class(
        "M001", 101, today="2026-12-10"
    )

    assert fitness_class.reservations == ["M001"]
    assert fitness_class.available_spots() == 9
    assert gym.get_member_reservations("M001") == [fitness_class]

    # Cancel the reservation
    gym.cancel_reservation("M001", 101)

    assert fitness_class.reservations == []
    assert fitness_class.available_spots() == 10

    # Check out
    gym.check_out("M001")

    assert gym.get_current_occupancy() == 0
    assert gym.get_attendance_status("M001") == "checked_out"

    # Save and reload all data
    gym.save()

    loaded_gym = Gym()

    assert len(loaded_gym.members) == 1
    assert len(loaded_gym.classes) == 1
    assert loaded_gym.get_member("M001").name == "Alex"
    assert loaded_gym.get_class(101).reservations == []
    assert loaded_gym.get_current_occupancy() == 0


def test_unknown_member(gym):
    """Tests rejection of operations by unknown members."""

    gym.add_class(
        101, "Yoga", "John",
        "2026-12-15", "10:00 AM", 10
    )

    with pytest.raises(LookupError):
        gym.check_in("M999")

    with pytest.raises(LookupError):
        gym.book_class("M999", 101)

    assert gym.get_current_occupancy() == 0
    assert gym.get_class(101).reservations == []


def test_expired_membership(gym):
    """Tests rejection of expired memberships."""

    gym.add_member(
        "M001", "Alex", "Monthly",
        "2026-10-01", "2026-10-31"
    )

    gym.add_class(
        101, "Yoga", "John",
        "2026-12-15", "10:00 AM", 10
    )

    with pytest.raises(ValueError):
        gym.check_in("M001", today="2026-12-10")

    with pytest.raises(ValueError):
        gym.book_class(
            "M001", 101, today="2026-12-10"
        )

    assert gym.get_current_occupancy() == 0
    assert gym.get_class(101).reservations == []


def test_renewal_allows_check_in(gym):
    """Tests check-in after renewing an expired membership."""

    gym.add_member(
        "M001", "Alex", "Monthly",
        "2026-10-01", "2026-10-31"
    )

    gym.renew_member(
        "M001", 30, today="2026-12-10"
    )

    assert gym.get_membership_status(
        "M001", "2026-12-10"
    ) == "Active"

    gym.check_in("M001", today="2026-12-10")

    assert gym.get_current_occupancy() == 1


def test_reservation_capacity(gym):
    """Tests duplicate reservations and class capacity."""

    gym.add_member(
        "M001", "Alex", "Annual",
        "2026-12-01", "2027-12-01"
    )

    gym.add_member(
        "M002", "David", "Annual",
        "2026-12-01", "2027-12-01"
    )

    gym.add_class(
        101, "Yoga", "John",
        "2026-12-15", "10:00 AM", 1
    )

    gym.book_class("M001", 101, today="2026-12-10")

    # Prevent duplicate reservations
    with pytest.raises(ValueError, match="already"):
        gym.book_class("M001", 101, today="2026-12-10")

    # Prevent reservations when the class is full
    with pytest.raises(ValueError, match="full"):
        gym.book_class("M002", 101, today="2026-12-10")

    # Release the spot
    gym.cancel_reservation("M001", 101)

    gym.book_class("M002", 101, today="2026-12-10")

    assert gym.get_class(101).reservations == ["M002"]
    assert gym.get_class(101).available_spots() == 0


def test_gym_data_persistence(gym):
    """Tests restoring membership, attendance, and reservations."""

    gym.add_member(
        "M001", "Alex", "Annual",
        "2026-12-01", "2027-12-01"
    )

    gym.add_class(
        101, "Yoga", "John",
        "2026-12-15", "10:00 AM", 10
    )

    gym.check_in("M001", today="2026-12-10")
    gym.book_class("M001", 101, today="2026-12-10")

    gym.save()

    # Simulate restarting the program
    loaded_gym = Gym()

    assert loaded_gym.get_member("M001").name == "Alex"
    assert loaded_gym.get_current_occupancy() == 1
    assert loaded_gym.get_class(101).reservations == ["M001"]

    # Prevent duplicate operations after restarting
    with pytest.raises(ValueError):
        loaded_gym.check_in("M001", today="2026-12-10")

    with pytest.raises(ValueError):
        loaded_gym.book_class(
            "M001", 101, today="2026-12-10"
        )

    # Verify that restored records can still be modified
    loaded_gym.cancel_reservation("M001", 101)
    loaded_gym.check_out("M001")
    loaded_gym.save()

    final_gym = Gym()

    assert final_gym.get_current_occupancy() == 0
    assert final_gym.get_class(101).reservations == []
