# Web Automation with Selenium

A simple Python application that automates web interactions using Selenium through a user-friendly Tkinter graphical interface.

## Features

* Graphical user interface built with Tkinter
* Automated browser interaction using Selenium
* Credentials loaded securely from a `.env` file
* Automatic file/image downloads
* Simple and easy to use

## Project Structure

```text
.
├── main.py              # Selenium automation logic
├── gui.py               # Tkinter GUI
├── requirements.txt
├── README.md
└── .env                 # Not included in the repository
```

## Requirements

* Python 3.10 or newer
* Google Chrome
* ChromeDriver (or Selenium Manager included with recent Selenium versions)

## Installation

1. Clone the repository.

2. Create a virtual environment:

```bash
python -m venv venv
```

3. Activate the virtual environment.

**Linux/macOS**

```bash
source venv/bin/activate
```

**Windows**

```cmd
venv\Scripts\activate
```

4. Install the required packages:

```bash
pip install -r requirements.txt
```

### Linux Only

Tkinter is a system package and is **not** installed through `pip`.

If you receive `ModuleNotFoundError: No module named 'tkinter'`, install it with:

```bash
sudo apt update
sudo apt install python3-tk
```

## Environment Variables

Create a `.env` file in the project directory:

```env
USERNAME=your_username
PASSWORD=your_password
```

## Running the Application

Start the graphical interface:

```bash
python gui.py
```

