
# WBS 4.4 – Member and Librarian Groups

## 1. Introduction

This work package focuses on creating Member and Librarian
groups in the Digital Library and Book Borrowing System.

The purpose is to organise users according to their roles
and give each group the correct permissions.

## 2. Objectives

- Create a Member group.
- Create a Librarian group.
- Assign permissions to both groups.
- Allow Members to view library catalogue information.
- Allow Librarians to manage catalogue records.
- Automate group creation using Django migrations.
- Test the group permissions.

## 3. Implementation

Django's built-in authentication and permission system
was used to create the groups.

A database migration named:

0002_create_member_librarian_groups.py

was created to automatically create the two groups
and assign their permissions.

## 4. Member Permissions

The Member group has permission to:

- View books.
- View authors.
- View categories.
- View publishers.

Members do not receive add, change or delete permissions
for these catalogue records.

## 5. Librarian Permissions

The Librarian group has permission to:

- View books, authors, categories and publishers.
- Add new catalogue records.
- Change existing catalogue records.
- Delete catalogue records.

## 6. Testing

Automated tests were added to library/tests.py.

The tests check:

- Members can view catalogue information.
- Members cannot add, change or delete catalogue records.
- Members belong to the Member group.
- Librarians have the required catalogue permissions.
- Librarians belong to the Librarian group.
- The existing homepage still loads successfully.

Test command:

python manage.py test library

Result: 6 tests passed successfully.

## 7. Migration

The migration was applied successfully using:

python manage.py migrate

The database confirmed:

Applying library.0002_create_member_librarian_groups... OK

A backup of the database was also created before
applying the migration.

## 8. Conclusion

WBS 4.4 successfully created the Member and Librarian
groups and assigned the required catalogue permissions.

The automated tests passed, confirming that the
permissions are assigned correctly.

The implementation provides a foundation for
role-based access control in the library system.

Note: Actual restrictions on individual pages and views
must also be enforced when the relevant application
features are implemented.
