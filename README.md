# ATS Intelligence – Resume Matcher

An intelligent resume analysis tool that helps candidates understand how well their resume matches a job description and identify areas for improvement.

ATS Intelligence combines Natural Language Processing (NLP) with Google's Gemini API to provide a resume match score, skill comparison, and actionable recommendations.

## Overview

Applying for jobs often means tailoring your resume to match specific job requirements. However, identifying missing skills, improving project descriptions, and understanding keyword compatibility can be time-consuming.

ATS Intelligence simplifies this process. Upload your resume and a job description in PDF format to receive a compatibility score and a detailed review of your resume.

## Features

- **Resume Matching:** Calculates resume and job description similarity using TF-IDF and Cosine Similarity.
- **PDF Text Extraction:** Extracts content from uploaded resume and job description PDFs.
- **Text Preprocessing:** Uses tokenization, stopword removal, punctuation removal, and lemmatization.
- **Skill Analysis:** Identifies matched, partially demonstrated, and missing skills using Gemini.
- **Resume Recommendations:** Generates suggestions to improve resume sections and better communicate relevant experience.
- **Interactive Dashboard:** Displays the match score and key improvement points.
- **Detailed Resume Review:** Provides a separate page with detailed skill analysis and recommendations.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Flask | Web application framework |
| HTML & CSS | Frontend development |
| JavaScript | Interactive dashboard |
| Scikit-learn | TF-IDF and Cosine Similarity |
| NLTK | Text preprocessing |
| PyPDF2 | PDF text extraction |
| Google Gemini API | Contextual resume analysis |
| python-dotenv | Environment variable management |
| Chart.js | Match score visualization |

## How It Works

1. **Upload Documents:** The user uploads a resume and job description in PDF format.
2. **Extract Text:** PyPDF2 extracts text from both documents.
3. **Preprocess Text:** NLTK cleans and normalizes the extracted text.
4. **Calculate Match Score:** TF-IDF converts text into numerical vectors, and Cosine Similarity calculates their similarity.
5. **Analyze with Gemini:** Gemini compares the resume with the job description and generates structured feedback.
6. **View Results:** The dashboard displays the compatibility score and key improvement points.
7. **Explore Recommendations:** Users can open the detailed suggestions page to review skill gaps and recommendations.

## Project Structure

```text
ATS-Intelligence/
│
├── app.py
├── gemini_analyzer.py
├── .env
├── README.md
│
└── templates/
    ├── home.html
    └── suggestions.html
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd ATS-Intelligence
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install Flask PyPDF2 scikit-learn nltk google-genai python-dotenv
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Make sure your Gemini client is configured to read the environment variable. Never upload your actual API key to GitHub.

### 5. Download NLTK resources

Run the following Python commands:

```python
import nltk

nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')
nltk.download('wordnet')
```

### 6. Run the application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

## Future Improvements

- Store analysis reports using MongoDB.
- Add resume section-wise scoring.
- Support additional document formats.
- Improve skill extraction and contextual matching.
- Allow users to download an improved resume report.
- Add resume comparison across multiple job descriptions.

## Important Note

The match percentage represents textual similarity between the resume and job description. It should not be interpreted as a guarantee of ATS selection or hiring success.

Similarly, skills identified as missing are skills not clearly evidenced in the uploaded resume, not necessarily skills the candidate does not possess.

---

**Built with Python, NLP, Flask and Google Gemini.**
