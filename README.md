# Newspaper Agency

Newspaper Agency is a Django portfolio project for managing newspapers,
their topics, and the redactors responsible for publishing them.

## Features

- Authentication for redactors
- Newspaper, topic, and redactor management
- Create, read, update, and delete operations
- Assigning multiple redactors to a newspaper
- Searching newspapers by title
- Searching redactors by username
- Django Admin integration
- Responsive Bootstrap 5 interface

## Database structure

![Database structure](docs/database-diagram.svg)

- One topic can be used by multiple newspapers.
- Each newspaper belongs to one topic.
- Newspapers and redactors have a many-to-many relationship.

## Screenshots

### Home page

![Home page](docs/screenshots/home.png)

### Newspapers

![Newspaper list](docs/screenshots/newspaper-list.png)
![Newspaper details](docs/screenshots/newspaper-detail.png)

### Topics

![Topic list](docs/screenshots/topic-list.png)
![Topic details](docs/screenshots/topic-detail.png)

### Redactors

![Redactor list](docs/screenshots/redactor-list.png)
![Redactor details](docs/screenshots/redactor-detail.png)

### Authentication

![Login page](docs/screenshots/login.png)

## Installation

Python must be installed on your computer.

```shell
git clone https://github.com/vladiukdaria-debug/newspaper_agency.git
cd newspaper_agency
python -m venv .venv
```

Activate the virtual environment on Windows:

```shell
.venv\Scripts\activate
```

On macOS or Linux:

```shell
source .venv/bin/activate
```

Install dependencies and prepare the database:

```shell
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
```

Run the development server:

```shell
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser.

## Running tests

```shell
python manage.py test
```

## Technologies

- Python
- Django
- SQLite
- HTML and CSS
- Bootstrap 5
