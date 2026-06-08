# Scam Detector Bot

A student-friendly web application designed to help users identify potentially fraudulent SMS messages, emails, WhatsApp messages, job offers, and investment opportunities. 

## System Overview

The Scam Detector Bot is a rule-based detection system that uses predefined keywords, patterns, and categories to calculate a risk score for a given message. It classifies messages into three categories: Safe, Suspicious, or Likely Scam, and provides the user with specific reasons for the classification.

## Problem Statement

With the continuous rise of digital communication, individuals are increasingly targeted by various forms of scams, including phishing, smishing, and social engineering. It is often difficult for the average user to distinguish a legitimate message from a fraudulent one. 

## Objectives

- Provide a simple, intuitive web interface for message analysis.
- Implement a rule-based logic engine to evaluate risk based on keywords, urgency tactics, and sensitive information requests.
- Educate users by displaying the exact reasons why a message was flagged.
- Maintain a local history of all scans for statistical overview and dashboard presentation.

## Features

- **Message Analysis:** Users can paste messages and select the context category (e.g., SMS, Email, Job Offer).
- **Rule-based Scam Detection:** Uses a weighted scoring system based on suspicious keywords and contextual patterns.
- **Detailed Results:** Displays a risk score (0-100%), classification (Safe, Suspicious, Likely Scam), and detection reasons.
- **Scan History:** Saves all scans to a local SQLite database for future review.
- **Dashboard:** A visual overview of scan statistics using simple charts.

## Technologies Used

- **Frontend:** HTML5, CSS3 (Vanilla), JavaScript, Chart.js
- **Backend:** Python, Flask Framework
- **Database:** SQLite

## Database Design

The application uses a simple SQLite database (`scam_detector.db`) with a single table:

### Table: `scans`
- `id` (INTEGER, Primary Key, Auto-increment)
- `message` (TEXT): The original message submitted for analysis.
- `category` (TEXT): The context category selected by the user.
- `score` (INTEGER): The calculated risk score (0-100).
- `classification` (TEXT): "Safe", "Suspicious", or "Likely Scam".
- `reasons` (TEXT): A JSON-serialized list of reasons for the classification.
- `scan_date` (DATETIME): The timestamp of when the scan occurred.

## Installation Guide

### Prerequisites
- Python 3.x installed on your system.
- Basic understanding of command-line operations.

### Steps to Run Locally

1. **Clone or Download the Project**
   Download the project files to your local machine and navigate to the project directory.

2. **Set up a Virtual Environment (Optional but recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```

3. **Install Dependencies**
   The project requires the `Flask` library. Install it using pip:
   ```bash
   pip install Flask
   ```

4. **Run the Application**
   Start the Flask development server:
   ```bash
   python app.py
   ```

5. **Access the App**
   Open your web browser and navigate to: `http://127.0.0.1:5000/`

## Future Improvements

- Implement Machine Learning (NLP) models instead of simple keyword matching.
- Add user authentication to allow individual user accounts and personal scan histories.
- Integrate an API to check URLs against known malicious databases (e.g., Google Safe Browsing API).
- Support file uploads (e.g., images of text messages) using OCR to extract the text automatically.

---
*Developed as a University Software Engineering Assignment.*
