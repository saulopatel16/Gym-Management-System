# Gym Management System

CPE/EE 551 - Python Final Project

## Project Overview

We developed a gym management system using Python. The system integrates membership management, attendance tracking, and fitness class reservations.

Administrators can manage members and fitness classes, while members can check their membership status, check in and out, and reserve fitness classes.

## Features

### Administrator

- Add, search, and update members.
- Check membership status and renew memberships.
- Create and view fitness classes.
- View attendance statistics and charts.

### Member

- View membership information and status.
- Check in and check out.
- View current gym occupancy.
- Book and cancel fitness class reservations.
- View personal reservations.

### Data Management

- Save and load data using CSV files.
- Analyze attendance records using Pandas.
- Generate attendance charts using Matplotlib.
- Handle invalid inputs, duplicate operations, and class capacity limits.

## Installation

The project was tested using Python 3.14.

Clone the repository:

```bash
git clone https://github.com/saulopatel16/Gym-Management-System.git
cd Gym-Management-System
```

Install the required packages:

```bash
python -m pip install -r requirements.txt
```

For Windows users using Python 3.14:

```bash
py -3.14 -m pip install -r requirements.txt
```

## How to Run

1. Open the project folder in Visual Studio Code.
2. Install the Python and Jupyter extensions.
3. Open `main.ipynb`.
4. Select the Python kernel with the required packages installed.
5. Run the code cell.
6. Follow the interactive menu instructions.

## Project Structure

| File | Description |
| --- | --- |
| `main.ipynb` | Main program |
| `gym.py` | System integration |
| `gym_ui.py` | Interactive user interface |
| `member.py` | Membership management |
| `attendance.py` | Attendance and occupancy tracking |
| `attendance_analysis.py` | Pandas data analysis |
| `attendance_visualization.py` | Matplotlib visualization |
| `fitness_class.py` | Fitness classes and reservations |
| `tests/` | Automated tests |
| `test_fitness_class.py` | Fitness class tests |
| `requirements.txt` | Required Python packages |

## Data and Storage

All member information and fitness class schedules are fictional and created by our team.

The system uses three CSV files to store data:

- `members.csv` - Membership information.
- `attendance.csv` - Check-in and check-out records.
- `fitness_classes.csv` - Fitness classes and reservations.

Local CSV files and generated attendance charts are excluded from the GitHub repository through `.gitignore`.

When running the program for the first time, the system starts with no members, fitness classes, or attendance records. Users can add members and fitness classes through the administrator menu.

CSV files are automatically created during program operation. Saved data will be restored when the program is restarted.


## Testing

The project uses Pytest for unit testing and system integration testing.

Run all tests:

```bash
python -m pytest -q
```

For Windows users using Python 3.14:

```bash
py -3.14 -m pytest -q
```

All 44 automated tests passed during system integration testing.

## Team Members and Contributions

### Saulo Patel

- GitHub: saulopatel16
- Email: spatel35@stevens.edu
- Membership management, member validation, membership status, and renewal.

### Zhen Yang

- GitHub: YatogamiTohka-B
- Email: zyang98@stevens.edu
- ID: 20032725
- Attendance management, occupancy tracking, Pandas analysis, Matplotlib visualization, automated testing, system integration, CSV improvements, and interactive user interface.

### Kenneth Seinshin

- GitHub: kseinshi
- Email: kseinshi@stevens.edu
- Fitness class management, reservations, cancellations, capacity validation, CSV storage, and automated testing.

## Limitations

The system uses local CSV files and provides separate administrator and member operation modes without password-based authentication.

## Demonstration Video

YouTube Unlisted Link: To be added.
