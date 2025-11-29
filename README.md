# ChatApp

A Django-based chat application.

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

## Installation & Setup

1.  **Clone the repository** (if you haven't already):

    ```bash
    git clone <repository-url>
    cd ChatApp
    ```

2.  **Create a virtual environment**:

    It is recommended to use a virtual environment to manage dependencies.

    ```bash
    # Windows
    python -m venv venv

    # macOS/Linux
    python3 -m venv venv
    ```

3.  **Activate the virtual environment**:

    ```bash
    # Windows
    .\venv\Scripts\activate

    # macOS/Linux
    source venv/bin/activate
    ```

4.  **Install dependencies**:

    ```bash
    pip install -r requirements.txt
    ```

## Database Setup

1.  **Navigate to the project directory**:

    The Django project is located in the `myChat` directory.

    ```bash
    cd myChat
    ```

2.  **Apply migrations**:

    Initialize the database by running migrations.

    ```bash
    python manage.py migrate
    ```

3.  **Create a superuser (Optional)**:

    To access the Django admin panel.

    ```bash
    python manage.py createsuperuser
    ```

## Running the Application

1.  **Start the development server**:

    Ensure you are in the `myChat` directory (where `manage.py` is located) and your virtual environment is active.

    ```bash
    python manage.py runserver
    ```

2.  **Access the application**:

    Open your web browser and go to:
    [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

## Project Structure

-   `myChat/`: Contains the Django project files.
    -   `apps/`: Custom Django applications (`accounts`, `chat`).
    -   `templates/`: HTML templates.
    -   `myChat/`: Project settings and configuration.
    -   `manage.py`: Django's command-line utility.
-   `requirements.txt`: List of Python dependencies.
-   `venv/`: Python virtual environment (excluded from version control).
