# eMall Property Management System

A web-based Property Management System developed as a DBMS mini project.
The application helps administrators manage commercial properties,
tenant information, lease details, rent payments, and maintenance
requests through a centralized system.

## Project Overview

Managing properties manually can be time-consuming and may lead to
duplicate records, missing information, and difficulty tracking rental
activities. The eMall Property Management System provides an organized
way to store, update, search, and retrieve property-related information
using a MySQL database.

## Features

-   **Login:** Provides access to the property management dashboard for
    authorized users.
-   **Property Management:** View and manage property records.
-   **Add Property:** Enter property type, size, rent amount, and
    availability status.
-   **Edit Property:** Update existing property information.
-   **Delete Property:** Remove property records that are no longer
    needed.
-   **Search:** Find property records using keywords.
-   **Tenant Management:** Maintain tenant details and contact
    information.
-   **Lease Management:** Record lease agreements, including start and
    end dates.
-   **Payment Management:** Store rent payment amounts, dates, and
    payment details.
-   **Maintenance Management:** Record property maintenance issues and
    track their status.

## Technology Stack

-   **Frontend:** HTML, CSS, JavaScript
-   **Backend:** Python (Flask)
-   **Database:** MySQL

## Database Modules

The database is organized around the following main tables:

  -----------------------------------------------------------------------
  Table                               Purpose
  ----------------------------------- -----------------------------------
  `PROPERTY`                          Stores property details, rent
                                      amount, and availability status.

  `TENANT`                            Stores tenant information.

  `LEASE`                             Connects tenants with properties
                                      and stores lease dates.

  `PAYMENT`                           Stores rent payment records
                                      associated with a lease.

  `MAINTENANCE`                       Stores maintenance requests
                                      associated with a property.
  -----------------------------------------------------------------------

Primary keys and foreign keys are used to connect related records and
maintain referential integrity.

## Database Normalization

The database design follows normalization principles to organize
information and reduce unnecessary duplication. The data is separated
into Property, Tenant, Lease, Payment, and Maintenance tables. This
structure helps improve consistency and makes records easier to
maintain.

## Running the Project

1.  Install Python and MySQL on your computer.
2.  Clone or download this repository.
3.  Install the Python packages listed in `requirements.txt` (if the
    project includes one).
4.  Create the project database in MySQL.
5.  Update the database connection settings in the Flask application
    with your local MySQL username, password, and database name.
6.  Run the Flask application using the start-up command specified in
    your project.
7.  Open the local address shown by Flask in your web browser.

> **Note:** Update the database name, configuration values, and run
> command above to match the actual files in your repository. Do not
> upload database passwords or other secret credentials to GitHub.

## Project Structure

The exact file structure may vary depending on the files in the
repository. A typical Flask project may contain:

``` text
emall-property-management/
├── app.py
├── templates/
├── static/
├── database/
└── README.md
```

## Future Enhancements

-   Online rent payment integration.
-   Email or SMS reminders for rent and lease expiry.
-   More detailed reports and dashboards.
-   Role-based access for administrators and property owners.
-   Mobile-friendly interface.

## Author

**Devika E**\
**Register Number:** 311124205013\
**Department:** Information Technology\
**College:** Loyola-ICAM College of Engineering and Technology

## Academic Project

This project was developed as a DBMS mini project to demonstrate
database design and web-based property management operations.
