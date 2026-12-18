## Account CRUD API

### Introduction
This project is a backend service for user accounts and messaging. It supports registration, login, account updates and deletion, and sending, viewing, and deleting messages.

> This project was developed during a research group onboarding process to explore the tools and technologies used by the team. It provides a backend only.

## How it works
The API uses Flask routes to receive requests, controllers to validate input and handle application logic, and data access objects (DAOs) to read from and write to a MySQL database. Authentication tokens protect account and message operations. The database connection is configured through environment variables in `src/Functions.py`.

During development, the project moved from SQLite to MySQL, with MySQL run in Docker for local development and testing. The API and database were later deployed to Microsoft Azure, and the endpoints were tested with Postman.

### Code structure and request flow
```mermaid
flowchart TD
    Client[API client / Postman] -->|HTTP request| Flask[Flask app: src/app.py]

    Flask -->|/app/register, /app/login, /app/users/...| UsersController[Users controller]
    Flask -->|/app/messages, /app/inbox/..., /app/sent/..., /app/messages/...| MessagesController[Messages controller]

    UsersController --> Validation[Data validation]
    MessagesController --> Validation
    UsersController -->|authenticate or verify token| AuthDAO[AuthenticationDAO]
    MessagesController -->|verify token| AuthDAO
    UsersController --> UserDAO[UserDAO]
    MessagesController --> MessageDAO[MessageDAO]

    UserDAO --> DBConnect[db_connect in src/Functions.py]
    MessageDAO --> DBConnect
    AuthDAO --> DBConnect
    DBConnect -->|mysql.connector connection and cursor| MySQL[(MySQL database)]

    MySQL --- UsersTable[(users)]
    MySQL --- AuthTable[(authentication)]
    MySQL --- MessagesTable[(messages)]
    MySQL --- RecipientsTable[(recipients)]

    MySQL -->|query results| DBConnect
    DBConnect -->|DAO result| UserDAO
    DBConnect -->|DAO result| MessageDAO
    DBConnect -->|DAO result| AuthDAO
    UserDAO --> UsersController
    MessageDAO --> MessagesController
    AuthDAO --> UsersController
    AuthDAO --> MessagesController
    UsersController -->|JSON response and HTTP status| Flask
    MessagesController -->|JSON response and HTTP status| Flask
    Flask --> Client
```

The route handlers pass request data to the relevant controller. Controllers validate input and, for protected operations, check the user's token through `AuthenticationDAO`. The DAOs run SQL through the shared `db_connect` helper and return results to the controller, which formats the HTTP response. Message operations can use both `messages` and `recipients`; inbox reads also update read status.


## Advisory 
Make sure you have fully read the repository's license rule before taking any actions.

