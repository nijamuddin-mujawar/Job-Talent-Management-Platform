# Job-Talent-Management-Platform (SkillConnect Backend)

**A job portal backend, like a small Naukri or LinkedIn Jobs, built with Python, Django and Django REST Framework.**

## In simple words

Job seekers can create an account, build their career profile (education, work experience, skills), search jobs, apply to them and track their applications. The platform also has AI tools that read a resume, compare it with a job description, and give feedback on interview answers.

This repository is the **backend**: the server, database and REST APIs that power the platform. The website UI is in a separate repository: [skillconnect-frontend](https://github.com/nijamuddin-mujawar/skillconnect-frontend).

**My role:** I designed and built this backend: the database models, REST APIs, JWT login, password reset, job and application flows, AI integration and the deployment setup.

## What the backend does

| Area | What it does |
|---|---|
| **Accounts** | Register, log in with JWT, view and update profile, forgot and reset password by email |
| **Career profile** | Add, edit and delete work experience, education and skills (each skill has a level from Beginner to Expert) |
| **Jobs** | List jobs with filters (category, job type, experience level, work mode, salary range), job details, categories and job stats |
| **Applications** | Apply to a job with a resume and cover letter, see your own applications and their status |
| **AI tools** | Resume analysis, resume vs job match, and interview answer feedback using the Groq API (Llama 3.3 70B) |
| **Newsletter** | Newsletter subscribe and contact form APIs |
| **API docs** | Swagger UI and ReDoc generated from the code |

## Backend skills shown in this project

- **REST API design** with Django REST Framework: generic class-based views, function views and serializers
- **Authentication:** JWT with SimpleJWT, access and refresh tokens, refresh token rotation and blacklisting
- **Access control:** protected endpoints need a logged-in user, and each user can only see and change their own profile data and applications
- **Database design:** custom user model, one-to-many relations (user → experience, education, skills, applications; job → applications), choice fields for status, job type and work mode, unique skill per user
- **Query filtering:** job search filters built from query parameters
- **Password reset:** one-time token stored in the cache for 1 hour, reset link sent by email through the Resend API
- **File handling:** resume upload, and PDF text extraction with PyPDF2 for AI analysis
- **Third-party API integration:** Groq chat completions API, with a fallback response when the AI service fails
- **Testing:** Django unit tests for users, experience, education, skills, registration and login (`accounts/tests.py`)
- **Deployment setup:** Gunicorn, WhiteNoise for static files, Cloudinary for media, `DATABASE_URL` config, Render blueprint (`render.yaml`), `Procfile`, build and start scripts

## Tech stack

- **Language:** Python 3
- **Framework:** Django 4.2, Django REST Framework
- **Auth:** djangorestframework-simplejwt (JWT)
- **Database:** PostgreSQL in production (via `DATABASE_URL`), SQLite for local development
- **AI:** Groq API (Llama 3.3 70B)
- **Email:** Resend API
- **Docs:** drf-yasg (Swagger / ReDoc)
- **Deployment:** Gunicorn, WhiteNoise, Cloudinary, Render

## Database models

```text
CustomUser ──┬── WorkExperience
             ├── Education
             ├── Skill (level 1-5)
             └── JobApplication ── Job

Subscriber, Contact   (newsletter app)
```

## API endpoints

Base path: `/api/`

### Accounts — `/api/accounts/`
| Method | Endpoint | Purpose |
|---|---|---|
| POST | `register/` | Create an account |
| POST | `login/` | Log in and get JWT tokens |
| GET, PUT | `profile/` | View or update your profile |
| POST | `forgot-password/` | Send a password reset link |
| POST | `reset-password/` | Set a new password with the reset token |
| GET, POST | `experience/` | List or add work experience |
| PUT, DELETE | `experience/<id>/` | Update or delete work experience |
| GET, POST | `education/` | List or add education |
| PUT, DELETE | `education/<id>/` | Update or delete education |
| GET, POST | `skills/` | List or add skills |
| PUT, DELETE | `skills/<id>/` | Update or delete a skill |

### Jobs — `/api/jobs/`
| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | List active jobs (filters supported) |
| GET | `<id>/` | Job details |
| GET | `categories/` | Job categories |
| GET | `stats/` | Job statistics |
| POST | `apply/` or `<job_id>/apply/` | Apply to a job |
| GET | `applications/` | Your applications |
| GET | `applications/<id>/` | One of your applications |

### AI — `/api/ai/`
| Method | Endpoint | Purpose |
|---|---|---|
| POST | `analyze-resume/` | Analyse a resume (PDF or text) |
| GET | `demo-analysis/` | Sample analysis without a resume |
| POST | `job-match/` | Compare a profile with a job description |
| POST | `interview-feedback/` | Feedback on an interview answer |

### Newsletter — `/api/newsletter/`
| Method | Endpoint | Purpose |
|---|---|---|
| POST | `subscribe/` | Subscribe to the newsletter |
| POST | `contact/` | Send a contact message |

### API documentation
- `/api/docs/` — Swagger UI
- `/api/redoc/` — ReDoc
- `/api/schema.json` — OpenAPI schema

## Project structure

```text
Job-Talent-Management-Platform/
├── core/          # settings, root URLs, AI (Groq) views
├── accounts/      # custom user, profile, experience, education, skills, auth
├── jobs/          # jobs and job applications
├── newsletter/    # subscribe and contact
├── templates/     # server-rendered pages
├── manage.py
├── requirements.txt
├── build.sh       # install dependencies, collect static files
├── start.sh       # run migrations at startup
├── Procfile       # gunicorn start command
└── render.yaml    # Render deployment blueprint
```

## Run it locally

```bash
# 1) Clone
git clone https://github.com/nijamuddin-mujawar/Job-Talent-Management-Platform.git
cd Job-Talent-Management-Platform

# 2) Create a virtual environment
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 3) Install dependencies
pip install -r requirements.txt

# 4) Add environment variables
cp .env.example .env             # then fill in SECRET_KEY and GROQ_API_KEY

# 5) Create the database tables
python manage.py migrate

# 6) Start the server
python manage.py runserver
```

Without `DATABASE_URL` the app uses a local SQLite database. Open `http://127.0.0.1:8000/api/docs/` to try the APIs.

## Run the tests

```bash
python manage.py test
```

## Author

**Nijamuddin Mujawar** — Python Backend Developer
- GitHub: [nijamuddin-mujawar](https://github.com/nijamuddin-mujawar)
- LinkedIn: [nijamuddin-mujawar](https://www.linkedin.com/in/nijamuddin-mujawar)
- Email: nijamujawar@gmail.com
