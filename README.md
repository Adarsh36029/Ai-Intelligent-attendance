# BioAttend AI — Intelligent Biometric Attendance System
**Developed by: Adarsh Singh**

![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Portal-000000?style=for-the-badge&logo=flask&logoColor=white)
![Supabase](https://img.shields.io/badge/Supabase-Database-3ECF8E?style=for-the-badge&logo=supabase&logoColor=white)

**BioAttend AI** is an end-to-end multimodal biometric attendance platform designed to prevent proxy attendance in classrooms and organizations. By combining **facial recognition**, **voice biometric verification**, and **dynamic QR check-ins**, the system provides fast, reliable identity verification across dedicated Student and Teacher portals.

---

## Demo Walkthrough

*(Demo video link will be added here shortly)*

* **Home & Role Selection:** Unified entry screen routing users to the **Student Portal** or **Teacher Portal**.
* **Biometric Enrollment:** Automated face-embedding capture and voiceprint registration linked to student profiles.
* **Live Attendance Verification:** Real-time webcam face matching paired with vocal passphrase verification and QR code validation.
* **Teacher Analytics Dashboard:** Live attendance logs, course enrollment management, and exportable attendance records.

---

## Key Features

* **Dual-Biometric Authentication:** Verifies user identity using 128-dimensional facial embeddings (`dlib` / `face_recognition`) alongside speaker voice embeddings (`Resemblyzer` / `Librosa`).
* **Role-Based Web Portals:** Separate workflows for teachers (course creation, session management, attendance monitoring) and students (biometric enrollment, course registration, one-click attendance).
* **QR Code Integration:** Generates and validates session-specific QR codes (`Segno` & `Pillow`) for rapid classroom check-ins.
* **Cloud Persistence & Security:** Stores user profiles, biometric encodings, and attendance logs in **Supabase (PostgreSQL)** with `bcrypt` password hashing.
* **Data Processing & Reporting:** Uses `Pandas` and `NumPy` to structure attendance metrics and generate clean session summaries.

---

## Tech Stack

| Category | Technologies & Libraries |
| :--- | :--- |
| **Language** | Python 3.11, SQL |
| **AI & Biometrics** | `dlib`, `face_recognition`, `Resemblyzer`, `Librosa`, `scikit-learn` |
| **Web Frameworks** | Streamlit (Biometric App), Flask, Gunicorn (Landing Portal) |
| **Database & Security** | Supabase (PostgreSQL), `bcrypt` |
| **Data & QR Utilities** | `Pandas`, `NumPy`, `Segno`, `Pillow` |

---

## Project Structure

```text
Ai-Intelligent-attendance-main/
├── ai-attendance-project-app-main/      # Core Streamlit biometric application
│   ├── src/
│   │   ├── components/                  # Custom UI headers, biometric dialogs & widgets
│   │   └── screens/                     # Student & Teacher portal views
│   └── app.py                           # Main Streamlit entry point
├── ai-attendance-project-landing-main/  # Flask web landing portal
├── .gitignore                           # Excludes virtual environments & secret credentials
└── README.md                            # Project documentation
```

---

## Local Setup & Installation

### 1. Clone the Repository
```bash
git clone [https://github.com/Adarsh36029/Ai-Intelligent-attendance.git](https://github.com/Adarsh36029/Ai-Intelligent-attendance.git)
cd Ai-Intelligent-attendance
```

### 2. Set Up Virtual Environment & Dependencies
```bash
cd ai-attendance-project-app-main
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configure Supabase Credentials
Create a `.streamlit/secrets.toml` file inside `ai-attendance-project-app-main/` and add your Supabase project URL and API key:
```toml
SUPABASE_URL = "your-supabase-project-url"
SUPABASE_KEY = "your-supabase-anon-key"
```

### 4. Run the Application
```bash
streamlit run app.py
```