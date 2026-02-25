# 🧘‍♂️ DRT — Daily Ritual Tracker (v2.1)

DRT is a minimalist, multi-user ritual tracking web app built with **Flask**, **Jinja2**, and **PostgreSQL**. It was designed with a strict philosophy: every component must do *one thing and one thing only*. No bloat, no shortcuts—just clean architecture and intentional flow.

## ✨ System Achievement: DRT v2.1 Production Deployment

* 🛠️ Successfully performed a full-cycle architectural overhaul. Transitioned the stack from a basic utility to a hardened, production-grade IAM system.
* 🛡️ Integrated Flask-Login with secure session persistence and enforced a 2-hour sliding window for session security. Hardened all data-access routes with IDOR-protection.
* 💾 Engineered a "Smart Sort" chronological migration. Developed and executed a self-healing maintenance script to convert legacy data into high-precision TIMESTAMP objects without data loss.
* 🚀 Executed a clean CI/CD workflow: local Docker image compilation, immutable artifact generation, and secure transfer to the Debian production server.
* ✅ System online. Integrity verified. Legacy data fully assimilated.

## 📋 Features

* 🔐 **Authentication** — Secure login/logout with scoped access to user data.
* 📋 **Add Rituals** — Create new rituals with clean form validation.
* 📖 **View Rituals** — Display rituals with advanced "Smart Sort" chronological ordering.
* ✏️ **Edit/Delete Rituals** — Modify rituals with strict IDOR ownership checks.
* 🧼 **Scoped Data Access** — Each user's rituals are fully isolated; no cross-access.
* 🎨 **Custom UI** — Bootstrap 5 + custom CSS with a hardened "Encryption Active" aesthetic.

## 🧱 Tech Stack

* **Frontend**: HTML5, Jinja2, Bootstrap 5, Custom CSS
* **Backend**: Flask, Python
* **Database**: PostgreSQL (via SQLAlchemy ORM)
* **Auth**: Flask-Login
* **Deployment**: Docker & Docker-Compose

## 🧠 Philosophy

DRT was built the hard way—by enforcing **single-responsibility** across every route, function, and template. Every feature was crafted with clarity and control in mind. This project is not just a web app—it’s a personal artifact of growth, discipline, and technical storytelling.

## 🚀 Getting Started

1. **Clone the repo**
   ```bash
   git clone [https://github.com/aymen27k/Daily_Ritual_Tracker-PostgreSQL-Version.git](https://github.com/aymen27k/Daily_Ritual_Tracker-PostgreSQL-Version.git)
   cd drt

## Made with discipline by Aymen Kalai Ezar © 2026
