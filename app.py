from PyPDF2 import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from nltk import word_tokenize
from string import punctuation
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from flask import *
import uuid
from gemini_analyzer import analyze_resume

wnl=WordNetLemmatizer()
tv=TfidfVectorizer()

def cleaner(text):
    text=text.lower()
    text=word_tokenize(text)
    text=[x for x in text if x not in punctuation]
    text=[x for x in text if x not in stopwords.words("english")]
    text=[wnl.lemmatize(x)for x in text]
    text=",".join(text)
    return text

def extractPDF(pdf):
    reader=PdfReader(pdf)
    text=""
    for page in reader.pages:
        text=text+page.extract_text()
    return text


app=Flask(__name__)
app.secret_key = "ats_resume_secret_key"

# Temporary in-memory storage for analysis results
analysis_store = {}
@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":

        resume_pdf = request.files.get("resume_pdf")
        jd_pdf = request.files.get("jd_pdf")

        resume_text = extractPDF(resume_pdf)
        jd_text = extractPDF(jd_pdf)

        clean_resume = cleaner(resume_text)
        clean_jd = cleaner(jd_text)

        vectors = tv.fit_transform([clean_resume, clean_jd])

        vector1 = vectors[0]
        vector2 = vectors[1]

        cs = cosine_similarity(vector1, vector2)
        cs = cs[0][0]
        cs = round(cs * 100, 2)

        score = float(cs)

        # Store extracted text for the next stage
        session["resume_text"] = resume_text
        session["jd_text"] = jd_text
        session["score"] = score

        # Generate Gemini analysis
        analysis = analyze_resume(resume_text, jd_text)

        # Store analysis using a unique ID
        analysis_id = str(uuid.uuid4())
        analysis_store[analysis_id] = analysis

        session["analysis_id"] = analysis_id

        return render_template(
            "home.html",
            score=score,
            analysis=analysis
        )

    return render_template("home.html")
    
@app.route('/suggestions')
def suggestions():

    analysis_id = session.get("analysis_id")

    if not analysis_id or analysis_id not in analysis_store:
        return redirect(url_for("home"))

    analysis = analysis_store[analysis_id]

    return render_template(
        "suggestions.html",
        analysis=analysis
    )

if __name__ =="__main__":
    app.run(debug=True,use_reloader=True)