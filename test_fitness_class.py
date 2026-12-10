
# Gym Management System
# Contribution 5 - Fitness Class Testing
# Kenneth Seinshin
# Integration Update - Member ID and CSV Regression Testing by Zhen Yang

"""This module tests fitness class and reservation functionality."""

import pytest
from fitness_class import FitnessClass, save_classes, load_classes


def test_book_class():
    """Tests booking a fitness class."""

    fitness_class = FitnessClass(
        101, "Yoga", "John", "2026-12-10", "10:00 AM", 20
    )

    fitness_class.book_class(1001)

    assert "1001" in fitness_class.reservations
    assert fitness_class.available_spots() == 19


def test_cancel_reservation():
    """Tests cancelling a fitness class reservation."""

    fitness_class = FitnessClass(
        101, "Yoga", "John", "2026-12-10", "10:00 AM", 20
    )

    fitness_class.book_class(1001)
    fitness_class.cancel_reservation(1001)

    assert "1001" not in fitness_class.reservations
    assert fitness_class.available_spots() == 20


def test_duplicate_reservation():
    """Tests prevention of duplicate reservations."""

    fitness_class = FitnessClass(
        101, "Yoga", "John", "2026-12-10", "10:00 AM", 20
    )

    fitness_class.book_class(1001)

    with pytest.raises(ValueError):
        fitness_class.book_class(1001)


def test_class_capacity():
    """Tests prevention of bookings beyond class capacity."""

    fitness_class = FitnessClass(
        101, "Yoga", "John", "2026-12-10", "10:00 AM", 2
    )

    fitness_class.book_class(1001)
    fitness_class.book_class(1002)

    with pytest.raises(ValueError):
        fitness_class.book_class(1003)

    assert fitness_class.available_spots() == 0


def test_invalid_cancellation():
    """Tests cancellation without an existing reservation."""

    fitness_class = FitnessClass(
        101, "Yoga", "John", "2026-12-10", "10:00 AM", 20
    )

    with pytest.raises(ValueError):
        fitness_class.cancel_reservation(1001)


def test_invalid_capacity():
    """Tests prevention of invalid class capacity."""

    with pytest.raises(ValueError):
        FitnessClass(
            101, "Yoga", "John", "2026-12-10", "10:00 AM", 0
        )


def test_save_and_load_classes(tmp_path):
    """Tests saving and loading fitness class information."""

    fitness_class = FitnessClass(
        101, "Yoga", "John", "2026-12-10", "10:00 AM", 20
    )

    fitness_class.book_class(1001)
    fitness_class.book_class(1002)

    filename = tmp_path / "fitness_classes.csv"

    save_classes([fitness_class], filename)
    loaded_classes = load_classes(filename)

    assert len(loaded_classes) == 1
    assert loaded_classes[0].class_id == 101
    assert loaded_classes[0].name == "Yoga"
    assert loaded_classes[0].capacity == 20
    assert loaded_classes[0].reservations == ["1001", "1002"]
    assert loaded_classes[0].available_spots() == 18


def test_alphanumeric_member_id_csv(tmp_path):
    """Tests saving and loading alphanumeric member IDs."""

    fitness_class = FitnessClass(
        101, "Yoga", "John", "2026-12-10", "10:00 AM", 20
    )

    fitness_class.book_class("M001")

    filename = tmp_path / "fitness_classes.csv"

    save_classes([fitness_class], filename)
    loaded_classes = load_classes(filename)

    assert loaded_classes[0].reservations == ["M001"]
    assert loaded_classes[0].available_spots() == 19


def test_duplicate_reservation_after_loading(tmp_path):
    """Tests duplicate reservation prevention after CSV loading."""

    fitness_class = FitnessClass(
        101, "Yoga", "John", "2026-12-10", "10:00 AM", 20
    )

    fitness_class.book_class(1001)

    filename = tmp_path / "fitness_classes.csv"

    save_classes([fitness_class], filename)
    loaded_class = load_classes(filename)[0]

    with pytest.raises(ValueError):
        loaded_class.book_class("1001")

    with pytest.raises(ValueError):
        loaded_class.book_class(1001)

    assert loaded_class.reservations == ["1001"]
    assert loaded_class.available_spots() == 19


def test_cancel_reservation_after_loading(tmp_path):
    """Tests reservation cancellation after CSV loading."""

    fitness_class = FitnessClass(
        101, "Yoga", "John", "2026-12-10", "10:00 AM", 20
    )

    fitness_class.book_class("1001")
    fitness_class.book_class("M001")

    filename = tmp_path / "fitness_classes.csv"

    save_classes([fitness_class], filename)
    loaded_class = load_classes(filename)[0]

    loaded_class.cancel_reservation(1001)
    loaded_class.cancel_reservation("M001")

    assert loaded_class.reservations == []
    assert loaded_class.available_spots() == 20

    # Verify that cancellations are preserved after saving again
    save_classes([loaded_class], filename)
    reloaded_class = load_classes(filename)[0]

    assert reloaded_class.reservations == []
    assert reloaded_class.available_spots() == 20
