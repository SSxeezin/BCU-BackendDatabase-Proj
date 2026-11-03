# 🎮 Online Videogames Database with User-Based Social Features

## 1. Project Overview

The Online Videogames Database with User-Based Social Features is a database-backed web application designed to help gamers discover video games, manage personal game collections and share their opinions through reviews and ratings.

The platform allows users to browse games, search by title, genre and platform, maintain personal gaming records and interact with other players through reviews.

The system aims to provide a reliable and organised gaming database while ensuring that each user's personal information and records remain separate.

## 2. Project Objectives

The main objectives of this project are to:

- Develop a searchable video game database.
- Allow users to maintain personal game collections.
- Implement a user-based review and rating system.
- Ensure users can only modify their own personal records.
- Maintain accurate and consistent game information.
- Prevent invalid data and unauthorised changes.

## 3. Main Features

### 🎮 Game Catalogue
- Browse available video games.
- Search games by title, genre and platform.
- View game descriptions and release information.
- View available gaming platforms.
- Allow authorised catalogue maintainers to correct game information.

### 📚 Personal Game Collections
- Add games to personal collections.
- Mark games as Owned, Played or Wanted.
- Update the status of existing games.
- Remove games from personal collections.
- Prevent duplicate entries.

### ⭐ Reviews and Ratings
- Submit ratings using an agreed rating scale.
- Write short reviews about games.
- View reviews submitted by other players.
- Edit personal reviews.
- Prevent users from editing other people's reviews.

### 👤 User Accounts
- Maintain separate user records.
- Identify users and their personal information.
- Protect personal collections and reviews from unauthorised changes.

### 🛡️ Data Validation
- Reject ratings outside the permitted range.
- Reject requests involving unknown games.
- Prevent unauthorised modifications.
- Ensure failed requests do not change existing records.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework and API development |
| Microsoft Access | Database design and management |
| Bruno | API testing |
| GitHub | Version control and team collaboration |

*The final database connection method will be agreed by the team.*

## 5. Team Members and Responsibilities

| Team Member | Role | Responsibilities |
|---|---|---|
| Ariel | Backend Developer | Game catalogue and search functionality |
| Hari Om | Backend Developer | User accounts and profiles |
| Ionut | Backend Developer | Reviews and ratings |
| Bless | Backend Developer | Personal game collections |
| Alishba | Database Developer | Games and Users database tables |
| Fizza | Database Developer | Reviews and GameCollections tables |
| Raiful | Database & Testing | Database support, integration and API testing |

## 6. Database Structure

The proposed database will contain the following tables:

- **Users:** Stores user account information.
- **Games:** Stores video game information.
- **Genres:** Stores game genres.
- **Platforms:** Stores gaming platforms.
- **Reviews:** Stores user reviews and ratings.
- **GameCollections:** Stores users' personal game collections and game statuses.

The database will use relationships to connect users, games, reviews and collections while maintaining data integrity.

## 7. Installation and Setup

### Requirements
- Python 3
- Flask
- Microsoft Access
- Bruno
- Git

### Clone the Repository

```bash
git clone YOUR-REPOSITORY-LINK
```

### Navigate into the Project

```bash
cd videogames-database
```

### Create a Virtual Environment

```bash
python -m venv venv
```

### Activate the Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Application

Once the Flask application has been configured:

```bash
python backend/app.py
```

Database connection instructions will be added once the team finalises the Microsoft Access integration.

## 8. Testing

The project will use Bruno to test API functionality.

Testing will cover:

- Valid and invalid requests.
- Game searching and retrieval.
- User account functionality.
- Adding and updating game collections.
- Submitting and editing reviews.
- Invalid ratings.
- Unknown games.
- Unauthorised access to personal records.
- Database consistency.

## 9. Team Collaboration

GitHub will be used to manage the project and allow all seven team members to contribute.

Team members should:

1. Work on their allocated responsibilities.
2. Create separate branches when developing features.
3. Commit changes regularly.
4. Push completed work to GitHub.
5. Review and test changes before merging.
6. Communicate with other team members when making changes that affect shared files.

## 10. Expected Outcome

The final outcome will be a functional, database-backed web service that allows players to discover video games, maintain personal collections and share reviews and ratings.

The system will prioritise data accuracy, user privacy, reliable database relationships and protection against invalid or unauthorised changes.

---

**Project:** Online Videogames Database with User-Based Social Features

**Development Team:** 7 Members

**Repository:** GitHub
