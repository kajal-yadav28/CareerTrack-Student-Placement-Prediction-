from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "placement_data.csv"
DB_PATH = ROOT / "data" / "careertrack.db"
MODEL_PATH = ROOT / "models" / "placement_model.joblib"

# column: (label, min, max, default, target, weight, advice)
FEATURES = {
    "cgpa": ("CGPA", 4.0, 10.0, 7.0, 8.0, 25, "Focus on high-credit subjects and revise weekly."),
    "internships": ("Internships", 0, 4, 0, 1, 15, "Apply for at least one internship or virtual internship."),
    "projects": ("Projects", 0, 8, 2, 3, 15, "Build a project and publish it on GitHub with a README."),
    "coding": ("Coding skill (0-10)", 0, 10, 5, 8, 20, "Practise coding problems daily, starting with arrays and strings."),
    "communication": ("Communication (0-10)", 0, 10, 5, 7, 15, "Do mock interviews and practise explaining your projects."),
    "aptitude": ("Aptitude score (0-100)", 0, 100, 60, 75, 10, "Take timed aptitude tests twice a week."),
}
COLUMNS = list(FEATURES) + ["backlogs"]
DEMO_NOTE = "Trained on synthetic DEMO data. Results do not represent real placement chances."
