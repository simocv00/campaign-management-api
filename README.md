# Campaign Management API

![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![SQLite](https://img.shields.io/badge/sqlite-%2307405e.svg?style=for-the-badge&logo=sqlite&logoColor=white)

A clean, RESTful API for managing marketing campaigns, built with **FastAPI** and **SQLModel**, keeping best practices and modern modular design in mind.

##  Features

- **Modern Stack**: Built entirely in Python using [FastAPI](https://fastapi.tiangolo.com/) and [SQLModel](https://sqlmodel.tiangolo.com/).
- **Modular Project Structure**: Properly separated models, database configurations, and route handling suitable for large-scale extensions.
- **RESTful Endpoints**: Full CRUD operations for managing models securely.
- **Automatic Documentation**: Built-in Swagger UI and ReDoc.
- **Data Validation & Protection**: Separated Base Models, DTOs (`CampaignCreate`, `CampaignRead`), and Database Models to explicitly prevent DB Integrity errors.

## 📁 Project Structure

```bash
📦 fatapi
 ┣ 📂 app
 ┃ ┣ 📂 routers         # API Route definitions
 ┃ ┃ ┗ 📜 campaigns.py  # Endpoints for Campaigns
 ┃ ┣ 📜 __init__.py
 ┃ ┣ 📜 database.py     # Engine and Session Dependency
 ┃ ┣ 📜 main.py         # FastAPI application and Lifespan startup
 ┃ ┗ 📜 models.py       # SQLModel classes and Validation Schemas
 ┣ 📜 .gitignore
 ┣ 📜 requirements.txt
 ┗ 📜 README.md
```

## 🛠️ Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone <YOUR_GITHUB_REPO_URL>
   cd fatapi
   ```

2. **Create a virtual environment (Recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On macOS/Linux
   # venv\Scripts\activate   # On Windows
   ```

3. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the Application:**
   ```bash
   uvicorn app.main:app --reload
   ```

## 📚 API Endpoints

Once running, navigate to `http://127.0.0.1:8000/docs` to see the automatically generated interactive Swagger API documentation.

| Method   | Endpoint                | Description                     |
| :---     | :---                    | :---                            |
| `GET`    | `/api/v1/`              | Health check                     |
| `GET`    | `/api/v1/campaigns/`    | Retrieve a list of all campaigns |
| `GET`    | `/api/v1/campaigns/{id}`| Retrieve a specific campaign     |
| `POST`   | `/api/v1/campaigns/`    | Create a new campaign            |
| `PUT`    | `/api/v1/campaigns/{id}`| Update an existing campaign      |
| `DELETE` | `/api/v1/campaigns/{id}`| Delete a campaign                |

## 🤝 Contributing

Contributions are welcome! Feel free to open an issue or submit a pull request.

## 📝 License

This project is licensed under the MIT License.
