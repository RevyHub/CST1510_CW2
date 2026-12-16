# COVID-19 Analytics Dashboard

**Module:** CST1510 - Programming for Data Science  
**Coursework:** CW2 - Continuous Project  
**Student:** Tom D Browne

## 1. Project Overview
The COVID-19 Analytics Dashboard is a application created with:
- Python
- SQLite
- Streamlit

The application allows users to explore COVID-19 statistics from countries around the world. The data includes confirmed cases, deaths, recoveries, testing figures and population data.
Users can register an account, log in securely and save countries to their personal favourites list.
The project demonstrates data processing, object-oriented programming, password hashing, SQLite database operations and data visualisation.

## 2. Features
![alt text](Images/Capture.JPG)
### COVID-19 Dashboard
- Display COVID-19 statistics by country.
- View total recorded cases and deaths.
- View the number of countries in the dataset.
- Compare COVID-19 cases across continents.
- Display the ten countries with the highest recorded cases.
- Explore the dataset using an interactive table.
### User Authentication
- Register new accounts.
- Log in using a username and password.
- Secure password hashing using bcrypt.
- Prevent unauthenticated access to the dashboard.
- Log out of the application.
![alt text](Images/Capture2.JPG)
### Favourite Countries
Registered users can:
- Add countries to their favourites.
- View previously saved countries.
- Update notes associated with a country.
- Delete saved favourites.
Each favourite is associated with a specific user account.

## 3. Technologies Used
| Technology | Purpose |
|------------|---------|
| Python | Main programming language |
| Streamlit | Web application interface |
| pandas | Data loading and analysis |
| SQLite | Database storage |
| bcrypt | Password hashing and verification |
| requests | Retrieving data from the API |
| pytest | Automated testing |
| Git and GitHub | Version control |

## 4. Data Source
COVID-19 statistics are retrieved from the disease.sh API.
API endpoint:
https://disease.sh/v3/covid-19/countries
The dataset includes:
- Country
- Continent
- Cases
- Deaths
- Recovered
- Tests
- Population
- Active cases
The data retrieval script processes the API response and saves the selected information into:
`DATA/raw.csv`
The saved dataset contains 231 records from the successful data retrieval performed during development.
The dashboard uses the saved CSV file rather than requesting new data every time it runs.
**Important:** The figures represent a saved dataset snapshot and should not be interpreted as current live COVID-19 statistics.

## 5. Installation
### Requirements
- Python 3
- pip
- Internet connection for installation and optional data updates
### Step 1: Download the repository
Clone the repository:
```bash
git clone https://github.com/RevyHub/CST1510_CW2.git
```
Enter the project directory:
```bash
cd CST1510_CW2
```
Alternatively, download the repository as a ZIP file and extract it.
### Step 2: Create a virtual environment
```bash
python -m venv .venv
```
Activate it on Windows PowerShell:
```powershell
.\.venv\Scripts\Activate.ps1
```
### Step 3: Install dependencies
```bash
python -m pip install -r requirements.txt
```
The requirements file contains the external Python packages needed by the project.
SQLite and pathlib are included with Python and do not require separate installation.

## 6. Running the Application
Start the Streamlit application:
```bash
python -m streamlit run app.py
```
Streamlit should provide a local address, usually:
http://localhost:8501
Open the address in a web browser.
The application automatically creates the SQLite database tables if they do not already exist.
### First-time use
1. Open the application.
2. Select the Register tab.
3. Create a username and password.
4. Return to the Login tab.
5. Enter your login credentials.
6. Explore the dashboard.
7. Add countries to your favourites.
8. Edit or delete favourites when needed.
9. Use Logout to end your session.

## 7. Updating the Dataset
The repository includes a saved CSV dataset, so the application can run without contacting the API.
To retrieve a new dataset, run:
```bash
python fetch_data.py
```
The script attempts to download data from disease.sh, processes the response and saves the results to:
`DATA/raw.csv`
If the API is unavailable, the previously saved dataset can still be used.

## 8. Project Structure
```text
CST1510_CW2/
|
|-- DATA/
|   |-- raw.csv
|
|-- tests/
|   |-- test_auth.py
|   |-- test_database.py
|
|-- app.py
|-- auth.py
|-- database.py
|-- fetch_data.py
|-- users.py
|-- models.py
|-- requirements.txt
|-- .gitignore
|-- README.md
```
### File Descriptions
| File | Purpose |
|------|---------|
| app.py | Streamlit interface, dashboard and user interactions |
| auth.py | Registration, login and bcrypt authentication |
| database.py | SQLite connections, tables and CRUD operations |
| fetch_data.py | API retrieval and data cleaning |
| users.py | User class and object representation |
| models.py | Additional project models |
| raw.csv | Saved COVID-19 dataset |
| test_auth.py | Authentication tests |
| test_database.py | Database operation tests |
| requirements.txt | Required Python packages |
| .gitignore | Files excluded from Git version control |

## 9. Database
The application uses SQLite to store account information and favourite countries.
### Users Table
Stores:
- User ID
- Username
- Password hash
Original passwords are not stored.
![alt text](Images/Capture3.JPG)
### Favourites Table
Stores:
- Favourite ID
- User ID
- Country
- Notes
The user ID links favourites to their registered owners.
SQL placeholders are used when inserting, retrieving, updating and deleting records.

## 10. Security
The application includes the following security features:
- Password hashing using bcrypt.
- Random salts generated during password hashing.
- Password verification using bcrypt.checkpw().
- Parameterised SQL queries.
- Login session management using Streamlit session state.
- Restricted access to dashboard functionality.
- User-specific database operations.
The local SQLite database is excluded from Git version control to avoid publishing account information.

## 11. Testing
Automated testing is performed using pytest.
Run all tests:
```bash
python -m pytest -v
```
The project currently contains nine automated tests.
### Authentication Tests
1. Password hashing.
2. Correct password verification.
3. Incorrect password rejection.
4. Successful registration.
5. Duplicate username rejection.
6. Successful login.
### Database Tests
7. Adding and retrieving favourites.
8. Updating favourite notes.
9. Deleting favourites.
The database tests use temporary SQLite databases to avoid modifying actual user accounts.
The latest recorded test run completed successfully:
**9 passed, 0 failed.**

## 12. Known Limitations
- The dashboard displays saved COVID-19 data rather than continuously updating statistics.
- API availability depends on the external data provider.
- User accounts are stored in a local SQLite database.
- The application is designed primarily for educational use.
- Additional input validation and security improvements would be needed before production use.

## 13. Future Improvements
Possible future improvements include:
- Country and continent filtering.
- More detailed data visualisations.
- Improved validation and error handling.
- Additional automated tests.
- Deployment to Streamlit Community Cloud.

## 14. Acknowledgements
COVID-19 data is provided by the disease.sh API.
The application was developed for CST1510 Coursework 2.
AI assisted support was used during development for code explanations, debugging guidance and documentation preparation. The implementation and testing were reviewed during development.
