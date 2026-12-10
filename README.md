
# Gym Management System

CPE/EE 551 - Python Final Project

## Project Overview

We developed a gym management system using Python to simplify daily gym operations. The system integrates membership management, attendance tracking, and fitness class reservations.

This system we developed allows administrators to manage members, renew memberships, create fitness classes, and analyze attendance records. Also, members can check their membership status, check in and out, view current gym occupancy, and book or cancel fitness classes. Overall, we wanted to create an effective gym management system that would make the process easier for both the manager and members, while still adding unique features like the ability to see our current gym occupancy.

## Features

### Administrator

- Add, search, view, and update members.
- Check membership status and renew memberships.
- Create and view fitness classes.
- View attendance statistics and charts.

### Member

- View membership information and status.
- Check in and check out.
- View current gym occupancy.
- View available fitness classes.
- Book and cancel fitness class reservations.
- View personal reservations.

### Data Management

- Save and load data using local CSV files.
- Analyze attendance records using Pandas.
- Generate attendance charts using Matplotlib.
- Handle invalid inputs, duplicate operations, expired memberships, and class capacity limits.

## Installation and Setup

All group members use Windows computers. The project was developed and tested on Windows using Python 3.14.10 and Visual Studio Code.

The following instructions are for Windows, we have not tested the program on macOS, so macOS compatibility has not been verified.

### Step 1: Install Required Software

Install the following software:

- Python 3.14: https://www.python.org/downloads/
- Git: https://git-scm.com/downloads
- Visual Studio Code: https://code.visualstudio.com/

Open Visual Studio Code and install the following extensions from the Extensions panel:

- Python by Microsoft
- Jupyter by Microsoft

### Step 2: Clone the Repository

Open Windows PowerShell and run:

```powershell
git clone https://github.com/saulopatel16/Gym-Management-System.git
cd Gym-Management-System
```

### Step 3: Create a Python Environment

Check the installed Python version:

```powershell
py -3.14 --version
```

Create a virtual environment:

```powershell
py -3.14 -m venv .venv
```

### Step 4: Install Dependencies

Run the following command from the project directory:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

The required libraries are:

| Library | Purpose |
| --- | --- |
| Pandas | Attendance data analysis |
| Matplotlib | Attendance data visualization |
| Pytest | Automated testing |
| IPykernel | Jupyter Notebook execution |
| IPython | Notebook output and image display |

All required packages are listed in `requirements.txt`.

### Step 5: Load Sample Data (Optional)

The repository includes sample data for testing and demonstration.

To load the sample data, run:

```powershell
New-Item -ItemType Directory -Force data
Copy-Item sample_data/*.csv -Destination data/ -Force
```

This copies the sample CSV files into the local data directory used by the program.

Only perform this step before starting the program. Running these commands again will overwrite existing local CSV records.

Without loading the sample data, the program starts with an empty dataset.

## How to Run

### Step 1: Open the Project

1. Open Visual Studio Code.
2. Select File > Open Folder.
3. Select the downloaded Gym-Management-System folder.
4. Open `main.ipynb` from the Explorer panel.

### Step 2: Select the Jupyter Kernel

1. Click Select Kernel in the upper-right corner of the Notebook.
2. Select Python Environments.
3. Choose the Python 3.14 environment located in `.venv`.
4. Make sure the selected environment contains the installed dependencies.

The environment created during installation uses:

```text
.venv\Scripts\python.exe
```

### Step 3: Start the Program

Click the Run button next to the main code cell.

The following menu will appear:

```text
==================================================
              GYM MANAGEMENT SYSTEM
==================================================
1. Administrator
2. Member
0. Exit
==================================================
```

Enter the corresponding menu number in the input box at the top of VS Code and press Enter.

### Step 4: Administrator Example

Using the provided sample data:

1. Enter `1` to access the administrator menu.
2. Enter `2` to view all registered members.
3. Enter `7` to view available fitness classes.
4. Enter `8` to view attendance statistics.
5. Enter `9` to generate and display the attendance chart.
6. Enter `0` to return to the main menu.

Administrators can also add members, update membership information, renew memberships, and create fitness classes.

### Step 5: Member Example

Using the original sample data:

1. Enter `2` from the main menu.
2. Enter member ID `M001`.
3. Enter `1` to view membership information.
4. Enter `2` to check in.
5. Enter `4` to view current gym occupancy.
6. Enter `5` to view fitness classes.
7. Enter `6` and class ID `101` to book the Yoga class.
8. Enter `8` to view personal reservations.
9. Enter `7` and class ID `101` to cancel the Yoga reservation.
10. Enter `3` to check out.
11. Enter `0` to return to the main menu.

Membership status depends on the current date. If a sample membership has expired, renew it through the administrator menu before testing check-in and reservation features.

### Step 6: Save and Exit

Enter `0` from the main menu to save the data and exit the program.

Saved records will be restored the next time the program is started.

## Project Structure

| `main.ipynb` | Main program and entry point |
| `gym.py` | Integrates all gym management modules |
| `gym_ui.py` | Administrator and member menus |
| `member.py` | Membership management and CSV storage |
| `attendance.py` | Attendance and occupancy tracking |
| `attendance_analysis.py` | Pandas attendance analysis |
| `attendance_visualization.py` | Matplotlib attendance visualization |
| `fitness_class.py` | Fitness classes and reservations |
| `test_fitness_class.py` | Fitness class tests |
| `tests/` | Unit and system integration tests |
| `sample_data/` | Sample datasets for demonstration |
| `data/` | Local runtime CSV files |
| `charts/` | Generated attendance charts |
| `requirements.txt` | Required Python packages |
| `.gitignore` | Excludes local and generated files |

The `Gym` class in `gym.py` contains `Member` and `FitnessClass` objects and connects the membership, attendance, and reservation modules.

## Data and Storage

The sample dataset was synthetically generated using ChatGPT for testing and demonstration purposes. All member information, attendance records, fitness classes, and reservations are fictional.

No external datasets or real customer information are used.

The original sample dataset contains:

- 8 registered members
- 4 fitness classes
- 7 class reservations
- 12 check-in records
- 9 check-out records
- 3 members currently inside the gym

The system uses local CSV files for persistent data storage.

| `members.csv` | Member information and membership dates |
| `attendance.csv` | Check-in and check-out records |
| `fitness_classes.csv` | Fitness classes and reservations |

The original sample files are included in `sample_data/`.

During program operation, data is saved locally in the `data/` directory. Generated attendance charts are saved in the `charts/` directory.

Local runtime data and generated charts are excluded from GitHub through `.gitignore`.

The system does not require an external database or an internet connection after installation.

## Testing

The project uses Pytest for unit testing and system integration testing.

To run all automated tests, open the terminal from the project directory and run:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

The automated tests cover membership management, attendance tracking, data analysis, visualization, fitness class reservations, CSV persistence, and system integration.

All 44 automated tests passed during system integration testing on Python 3.14.

## Course Requirements

### Part 1
| Meaningful classes and composition | `gym.py`, `member.py`, `fitness_class.py` |
| Meaningful functions | `attendance.py`, `member.py` |
| Two advanced libraries | `attendance_analysis.py`, `attendance_visualization.py` |
| Exception handling | `gym_ui.py`, `attendance.py`, `member.py` |
| Pytest test cases | `tests/`, `test_fitness_class.py` |
| Meaningful data I/O | `member.py`, `attendance.py`, `fitness_class.py` |
| Loops and conditional statements | `gym_ui.py`, `gym.py` |
| Mutable and immutable data types | Lists, dictionaries, strings, and integers in `member.py` and `attendance.py` |
| Operator overloading | `__str__()` and `__eq__()` in `member.py` |
| Docstrings, headers, and comments | Application modules |
| Use of `__name__` | `main.ipynb`, `member.py`, `fitness_class.py` |

### Part 2
| Comprehension | Dictionary comprehension in `attendance_analysis.py` |
| Built-in modules | `csv`, `datetime`, and `pathlib` |
| Generator expression | Occupancy calculation in `attendance.py` |
| Set operations | Membership update validation in `member.py` |

### Grading Rubric
| Program correctness | Unit tests, integration tests, and manual testing |
| Part 1 and Part 2 requirements | Course requirement tables above |
| Proper code structure | `main.ipynb` and separate Python modules |
| Naming and formatting | Descriptive names and organized Python code |
| Docstrings and comments | Application source files |
| Logical program flow | `gym.py` and `gym_ui.py` |
| Documentation and completeness | `README.md`, `requirements.txt`, and sample data |
| Project pitch and live demonstration | Project Video section |

## Team Members and Contributions

### Saulo Patel

- GitHub: saulopatel16
- Email: spatel35@stevens.edu
- Stevens ID: 20032964
- Contributions: Membership management, member validation, membership status, expiration tracking, and renewal.

### Zhen Yang

- GitHub: YatogamiTohka-B
- Email: zyang98@stevens.edu
- Stevens ID: 20032725
- Contributions: Attendance management, occupancy tracking, Pandas analysis, Matplotlib visualization, automated testing, system integration, CSV improvements, interactive user interface.

### Kenneth Seinshin

- GitHub: kseinshi
- Email: kseinshi@stevens.edu
- Stevens ID: 20034576
- Contributions: Fitness class management, reservations, cancellations, capacity validation, CSV storage, and automated testing.

## Limitations

The system uses local CSV files and is designed for single-user operation.

Administrator and member menus provide separate operation modes without password-based authentication.

Class schedule conflicts are not checked. Reservation eligibility is based on the current membership status.

## AI Assistance

We used ChatGPT to generate the synthetic sample dataset, provide debugging guidance when we encountered errors.

## Project Video

YouTube Unlisted Link: To be added.

## GitHub Repository

https://github.com/saulopatel16/Gym-Management-System
