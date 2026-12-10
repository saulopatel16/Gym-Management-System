
# Gym Management System
# Integration Update - Member Management Testing
# Zhen Yang

"""Tests member management, membership renewal, and CSV persistence."""

from datetime import date

import pytest

from member import (
    Member,
    add_member,
    find_member,
    update_member,
    renew_member,
    save_members,
    load_members
)


def test_add_find_update_member():
    """Tests adding, finding, and updating a member."""

    members = []

    member = add_member(
        members, "M001", "Alex",
        "Monthly", "2026-12-01", "2026-12-31"
    )

    assert len(members) == 1
    assert find_member(members, "M001") is member

    update_member(
        members, "M001",
        name="Alex Smith",
        membership_plan="Annual"
    )

    assert member.name == "Alex Smith"
    assert member.membership_plan == "Annual"


def test_duplicate_member_id():
    """Tests prevention of duplicate member IDs."""

    members = []

    add_member(
        members, 101, "Alex",
        "Monthly", "2026-12-01", "2026-12-31"
    )

    with pytest.raises(ValueError):
        add_member(
            members, "101", "David",
            "Annual", "2026-12-01", "2027-12-01"
        )

    assert len(members) == 1


def test_membership_status():
    """Tests membership status and remaining days."""

    member = Member(
        "M001", "Alex",
        "Monthly", "2026-12-01", "2026-12-31"
    )

    assert member.get_membership_status("2026-11-30") == "Not Started"
    assert member.get_membership_status("2026-12-01") == "Active"
    assert member.get_membership_status("2026-12-31") == "Active"
    assert member.get_membership_status("2027-01-01") == "Expired"

    assert member.is_active("2026-12-15")
    assert not member.is_active("2027-01-01")

    assert member.calculate_remaining_days("2026-12-15") == 16
    assert member.calculate_remaining_days("2027-01-01") == 0


def test_membership_renewal():
    """Tests renewal of active and expired memberships."""

    members = []

    active_member = add_member(
        members, "M001", "Alex",
        "Monthly", "2026-12-01", "2026-12-31"
    )

    expired_member = add_member(
        members, "M002", "David",
        "Monthly", "2026-10-01", "2026-10-31"
    )

    renew_member(members, "M001", 10, "2026-12-15")
    renew_member(members, "M002", 30, "2026-12-01")

    assert active_member.expiration_date == date(2027, 1, 10)
    assert expired_member.expiration_date == date(2026, 12, 31)

    assert expired_member.is_active("2026-12-15")


def test_save_and_load_members(tmp_path):
    """Tests saving and restoring member information."""

    members = []

    add_member(
        members, "M001", "Alex",
        "Annual", "2026-12-01", "2027-12-01"
    )

    add_member(
        members, 102, "David",
        "Monthly", "2026-12-01", "2026-12-31"
    )

    filename = tmp_path / "data" / "members.csv"

    save_members(members, filename)
    loaded_members = load_members(filename)

    assert filename.exists()
    assert len(loaded_members) == 2

    assert isinstance(loaded_members[0], Member)
    assert loaded_members[0].member_id == "M001"
    assert loaded_members[0].name == "Alex"
    assert loaded_members[0].membership_plan == "Annual"
    assert loaded_members[0].start_date == date(2026, 12, 1)
    assert loaded_members[0].expiration_date == date(2027, 12, 1)

    assert loaded_members[1].member_id == "102"
    assert loaded_members[1].name == "David"


def test_missing_member_file(tmp_path):
    """Tests loading a member file that does not exist."""

    filename = tmp_path / "missing_members.csv"

    assert load_members(filename) == []


def test_invalid_csv_header(tmp_path):
    """Tests rejection of invalid CSV headers."""

    filename = tmp_path / "members.csv"

    filename.write_text(
        "id,name\nM001,Alex\n",
        encoding="utf-8"
    )

    with pytest.raises(ValueError):
        load_members(filename)


def test_duplicate_members_in_csv(tmp_path):
    """Tests rejection of duplicate member IDs in CSV."""

    filename = tmp_path / "members.csv"

    filename.write_text(
        "member_id,name,membership_plan,start_date,expiration_date\n"
        "M001,Alex,Monthly,2026-12-01,2026-12-31\n"
        "M001,David,Annual,2026-12-01,2027-12-01\n",
        encoding="utf-8"
    )

    with pytest.raises(ValueError):
        load_members(filename)


def test_invalid_csv_record(tmp_path):
    """Tests rejection of incomplete CSV records."""

    filename = tmp_path / "members.csv"

    filename.write_text(
        "member_id,name,membership_plan,start_date,expiration_date\n"
        "M001,Alex,Monthly\n",
        encoding="utf-8"
    )

    with pytest.raises(ValueError):
        load_members(filename)
