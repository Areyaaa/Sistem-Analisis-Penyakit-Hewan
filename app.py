from flask import Flask, render_template, request, redirect, url_for, flash, session
import json
import os

app = Flask(__name__)
app.secret_key = "supersecretkey"
USERS_FILE = "users.json"

# Data penyakit yang diletakkan langsung di dalam app.py
DISEASES = [
    {
        "name": "Brucellosis",
        "description": "Penyakit menular yang menyerang sapi, kambing, babi, dan hewan ternak lainnya, disebabkan oleh bakteri genus Brucella sp.",
        "symptoms": [
            "Mata terlihat sayu atau kurang awas",
            "Ternak terlihat lemah",
            "Nafsu makan berkurang",
            "Ternak menyendiri atau terpisah dari kelompoknya"
        ],
        "treatment": [
            "Vaksinasi: Hewan ternak yang belum terinfeksi dapat divaksinasi untuk mencegah infeksi brucellosis.",
            "Isolasi: Hewan yang terinfeksi harus segera diisolasi dari kelompok lainnya untuk menghindari penyebaran.",
            "Pemusnahan: Dalam kasus yang parah, hewan yang terinfeksi mungkin perlu dimusnahkan.",
            "Kebersihan Lingkungan: Sanitasi kandang secara berkala sangat penting.",
            "Pengawasan dan Pengujian Rutin: Pemantauan melalui pengujian serologis secara rutin membantu mendeteksi dan mengontrol infeksi."
        ]
    },
    {
        "name": "Infectious Bovine Rhinotracheitis (IBR)",
        "description": "Penyakit infeksi saluran pernafasan pada sapi yang disebabkan oleh Herpesvirus.",
        "symptoms": [
            "Telinga anak sapi terkulai",
            "Rambut ternak kusam",
            "Kotoran ternak tidak normal"
        ],
        "treatment": [
            "Vaksinasi: Vaksinasi terhadap virus herpes bovine (BHV-1) penting untuk pencegahan IBR.",
            "Isolasi: Hewan yang menunjukkan gejala harus segera diisolasi.",
            "Pengobatan Simtomatik: Antibiotik dapat digunakan untuk mengontrol infeksi sekunder.",
            "Manajemen Stres: Mengurangi stres pada ternak dapat membantu memperkuat sistem kekebalan tubuh."
        ]
    },
    {
        "name": "Mastitis",
        "description": "Penyakit yang menyerang ambing sapi.",
        "symptoms": [
            "Kotoran ternak tidak normal",
            "Rambut ternak kusam",
            "Nafsu makan berkurang"
        ],
        "treatment": [
            "Antibiotik: Pengobatan dengan antibiotik adalah langkah utama untuk menangani mastitis.",
            "Pemerahan Teratur: Memerah susu secara teratur dapat membantu mencegah mastitis.",
            "Kebersihan dan Sanitasi: Sanitasi yang baik pada puting dan peralatan susu membantu mencegah infeksi."
        ]
    },
]

# Fungsi untuk memuat daftar pengguna dari JSON
def load_users():
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, "r") as f:
            return json.load(f)
    return []

# Fungsi untuk menyimpan daftar pengguna ke JSON
def save_users(users):
    with open(USERS_FILE, "w") as f:
        json.dump(users, f)

# Data gejala yang dapat dipilih pengguna
SYMPTOMS = [
    "Mata terlihat sayu atau kurang awas",
    "Telinga anak sapi terkulai",
    "Ternak terlihat lemah",
    "Nafsu makan berkurang",
    "Ternak menyendiri atau terpisah dari kelompoknya",
    "Rambut ternak kusam",
    "Kotoran ternak tidak normal"
]

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        role = request.form["role"]

        users = load_users()

        if any(user["username"] == username for user in users):
            flash("Username already exists. Please choose another one.")
            return redirect(url_for("register"))

        users.append({"username": username, "password": password, "role": role})
        save_users(users)
        flash("Registration successful! Please log in.")
        return redirect(url_for("login"))

    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        users = load_users()
        user = next((u for u in users if u["username"] == username and u["password"] == password), None)
        if user:
            session["username"] = user["username"]
            session["role"] = user["role"]
            flash("Login successful!")
            if user["role"] == "petugas":
                return redirect(url_for("dashboard_petugas"))
            elif user["role"] == "peternak":
                return redirect(url_for("dashboard_peternak"))
        else:
            flash("Invalid username or password.")
            return redirect(url_for("login"))

    return render_template("login.html")

@app.route("/dashboard_petugas")
def dashboard_petugas():
    if "role" in session and session["role"] == "petugas":
        # Mengambil hasil diagnosis dari session
        diagnosis_result = session.get('diagnosis_result', [])
        return render_template("dashboard_petugas.html", diagnosis=diagnosis_result)
    else:
        flash("Access denied.")
        return redirect(url_for("login"))

@app.route("/dashboard_peternak")
def dashboard_peternak():
    if "role" in session and session["role"] == "peternak":
        return render_template("dashboard_peternak.html")
    else:
        flash("Access denied.")
        return redirect(url_for("login"))

@app.route("/diagnosis", methods=["GET", "POST"])
def diagnosis():
    if "role" not in session:
        flash("Access denied. Please log in.")
        return redirect(url_for("login"))
    
    if request.method == "POST":
        animal_name = request.form["animal"]
        selected_symptoms = request.form.getlist("symptoms")

        # Logika pencocokan gejala untuk diagnosis
        diagnosis_result = []
        for disease in DISEASES:
            matched_symptoms = []
            for symptom in selected_symptoms:
                if symptom in disease["symptoms"]:
                    matched_symptoms.append(symptom)

            if matched_symptoms:
                diagnosis_result.append({
                    "disease": disease["name"],
                    "description": disease["description"],
                    "treatment": disease["treatment"],
                    "matched_symptoms": matched_symptoms
                })

        if not diagnosis_result:
            flash("Tidak ada penyakit yang sesuai dengan gejala yang dipilih.")

        # Menyimpan hasil diagnosis di session
        session['diagnosis_result'] = diagnosis_result
        
        return render_template("diagnosis_result.html", animal=animal_name, diagnosis=diagnosis_result)

    return render_template("diagnosis.html", symptoms=SYMPTOMS)

@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.")
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True)
