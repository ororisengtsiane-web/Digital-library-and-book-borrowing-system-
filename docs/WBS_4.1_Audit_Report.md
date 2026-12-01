# Work Package 4.1: Audit of the Existing Library Application

## 1. Introduction

This audit evaluates the existing Django library application before further development of the Digital Library and Book Borrowing System.

The purpose is to identify the existing functionality, reusable components, technical issues and additional features required to meet the project objectives.

## 2. Existing Project Structure

The project currently contains:

- digital_library/ - Main Django project configuration.
- library/ - Main library application.
- docs/ - Project documentation.
- myenv/ - Existing Python virtual environment.
- db.sqlite3 - Existing SQLite database.
- manage.py - Django management file.
- requirements.txt - Project dependencies.
- README.md - Project documentation file.

## 3. Existing Functionality

The following components have already been developed:

### 3.1 Database Models

The library application contains the following models:

- Author: Stores author names, biographies and countries.
- AuthorProfile: Stores additional author profile information.
- Category: Stores book categories.
- Publisher: Stores publisher names and countries.
- Book: Stores book information, including title, ISBN, genre, publication date, price, rating, language and cover image.

### 3.2 Administration

The Django administration area has registrations for:

- Authors
- Author profiles
- Categories
- Publishers
- Books

The administration classes include search fields, filters and list displays to help manage library information.

### 3.3 Database

The application contains an initial database migration named 0001_initial.py.

SQLite is configured as the default database engine.

### 3.4 Authentication and Security

Django's built-in authentication applications and password validation settings are included in the project configuration.

Environment variables are used to manage sensitive configuration information.

## 4. Identified Gaps

The audit identified the following features that still need development:

1. Book copy management to support multiple physical copies of one book title.
2. Member registration and profile management.
3. Librarian and member role management.
4. Book catalogue views and user-facing pages.
5. Book searching and filtering.
6. Borrowing records and loan management.
7. Due-date calculation and tracking.
8. Book return functionality.
9. Overdue book identification.
10. Member borrowing history.
11. Librarian dashboard.
12. Automated application tests.

The current views.py and tests.py files contain only their initial placeholder code.

The main URL configuration currently includes the Django administration route only.

## 5. Technical Findings

The project uses Django with SQLite and Pillow for image handling.

The requirements file specifies Django 6.1.3 and Python-dotenv 1.2.4.

During the initial environment check, the Python interpreter used in the terminal reported Django 6.1.2 and could not import the dotenv package.

This indicates an environment or dependency mismatch that requires verification using the project's existing virtual environment. No version changes are included in this audit.

## 6. Recommendations

The following improvements are recommended:

- Retain and build on the existing database models.
- Introduce a Book Copy model to manage individual physical copies.
- Implement member and librarian authentication and permissions.
- Develop the catalogue and book management features.
- Implement borrowing, returns and overdue tracking.
- Develop automated tests for important system functions.
- Improve project documentation.
- Verify the development environment without unnecessarily changing existing versions.

## 7. Conclusion

The audit shows that the existing application provides a useful foundation for the Digital Library and Book Borrowing System.

The existing author, category, publisher and book models can be reused and extended.

However, important functionality such as borrowing, returning books, member management, role-based permissions and testing still needs to be developed.

The project will therefore continue by improving the existing application rather than creating a completely new system.

## 8. Audit Status

Work Package: 4.1 - Audit of the Existing Library Application

Phase: 4 - Environment Setup

Deliverable: Existing application audit report

Status: Audit documented; environment verification and subsequent development remain outstanding.
