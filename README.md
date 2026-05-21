Graphic Shield is a graphical authentication system developed using Python, SQLite, and Selenium. The main objective of this project was to improve security by replacing traditional text-based passwords with image-based authentication.
In this system, users log in using graphical patterns instead of normal passwords, which helps reduce the risk of brute-force attacks and makes authentication more secure and user-friendly. SQLite was used to store user data securely, and Selenium was used for testing and automation.
In the Graphic Shield project, Selenium and PyTest played important roles in testing and validating the application.
Selenium was used for automation testing of the graphical login system. It helped automate user actions such as opening the application, selecting graphical patterns, clicking buttons, and verifying whether the login process worked correctly. Instead of testing manually again and again, Selenium made the testing process faster and more efficient.
PyTest was used for unit testing and validating the backend functionalities of the project. It helped check whether individual functions, authentication logic, and database operations were working as expected. With PyTest, I could identify bugs early and ensure the reliability of the application.
Together, Selenium and PyTest improved the quality, accuracy, and stability of the project by reducing manual errors and ensuring proper functionality of both frontend and backend components.
# 🛡️ GraphicShield

Image-based password authentication system that replaces traditional text passwords with visual pattern selection.

## Features
- Register with image pattern password
- Login using image sequence
- SQLite database for user storage
- Automated testing with Selenium

## Tech Stack
- Python
- Flask
- SQLite
- Selenium
- HTML/CSS/JavaScript

## How to Run
pip install -r requirements.txt
python app.py
