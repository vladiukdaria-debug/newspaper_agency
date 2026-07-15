# Newspaper Agency

Newspaper Agency is a Django project for managing newspapers, topics, and redactors responsible for publishing them.

## Features

- Authentication functionality for redactors
- Managing newspapers, topics, and redactors directly from the website
- Assigning multiple redactors to newspapers
- Searching newspapers by title
- Searching redactors by username
- Admin panel for managing the database
- Responsive Bootstrap interface

## Installation

Python must be installed on your computer.

Clone the repository:

```shell
git clone https://github.com/YOUR_USERNAME/newspaper_agency.git
```

Go to the project directory:

```shell
cd newspaper_agency
```

Create a virtual environment:

```shell
python -m venv .venv
```

Activate the virtual environment on Windows:

```shell
.venv\Scripts\activate
```

Activate the virtual environment on macOS or Linux:

```shell
source .venv/bin/activate
```

Install dependencies:

```shell
pip install -r requirements.txt
```

Apply migrations:

```shell
python manage.py migrate
```

Create a superuser:

```shell
python manage.py createsuperuser
```

Run the development server:

```shell
python manage.py runserver
```

The application will be available at:

```text
http://127.0.0.1:8000/
```

## Database Structure

The project contains three main models:

- `Topic` — represents a newspaper topic
- `Newspaper` — contains title, content, publication date, topic, and publishers
- `Redactor` — extends Django's `AbstractUser` and contains years of experience

One topic can have multiple newspapers.

One newspaper can have multiple redactors, and one redactor can be responsible for multiple newspapers.

## Technologies Used

- Python
- Django
- SQLite
- HTML
- CSS
- Bootstrap 5
