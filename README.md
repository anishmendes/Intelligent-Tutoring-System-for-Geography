Geography Intelligent Tutoring System (ITS) - World Capitals Quiz
Python
Tkinter
OWL Ontology
An adaptive quiz-based Intelligent Tutoring System for learning world capitals. Uses OWL ontology for knowledge representation (editable in Protégé) and Python/Tkinter for an engaging UI with multiple-choice questions, real-time scoring, theme toggle, and gamification elements.
Features

Interactive Quiz: 10 multiple-choice questions on world capitals, shuffled options from ontology.
Adaptive Feedback: Score-based tips (e.g., "Review basics!" for <50%).
Modern UI: Progress bar, flag images (optional), dark/light theme toggle, fade-in animations, confetti for high scores (8+/10).
Ontology Integration: Loads data from geography_quiz.owl via owlready2; edit in Protégé for custom questions.
Scoring & Progress: Real-time score updates with highlights; final report popup.

Demo Screenshots
Quiz UI (Light theme with progress)
Dark Theme (Dark theme toggle)
End Quiz (Final score & feedback)
(Add actual screenshots to /screenshots/ folder for GitHub rendering.)
Installation

Prerequisites:
Python 3.8+ (install from python.org).
Protégé (for ontology editing): Download from protege.stanford.edu.

Clone Repo:textgit clone https://github.com/yourusername/geography-its.git
cd geography-its
Install Dependencies:textpython3 -m pip install -r requirements.txt(requirements.txt includes owlready2, Pillow for images.)
Generate Ontology (runs automatically on first use, but manual if editing):textpython3 generate_owl.py
Optional: Add Flags:
Create flags/ folder.
Download PNG flags (e.g., france.png) from flagcdn.com and place inside.


Usage

Run the App:textpython3 main.py
Select answers via radio buttons → Click "Submit Answer".
Auto-advances after feedback (2s); toggle theme with top button.
Complete 10 questions → View final score & ontology review prompt.

Edit Ontology (for extension):
Open geography_quiz.owl in Protégé.
Add/modify Question individuals (e.g., new country, options via incorrectAnswer).
Save → Run python3 generate_owl.py (or reload app) to update quiz.


Project Structure
textgeography-its/
├── main.py                  # Tkinter UI (quiz interface)
├── ontology_loader.py       # Loads OWL data, shuffles options
├── quiz_logic.py            # Scoring & feedback logic
├── generate_owl.py          # Generates/exports OWL file
├── geography_quiz.owl       # OWL knowledge base (auto-generated)
├── requirements.txt         # Dependencies
├── flags/                   # Optional: Country flag images (PNG)
└── screenshots/             # Demo images
Ontology Interaction

In Protégé: View classes (Country, Question), properties (hasCapital, correctAnswer), individuals (10 Qs with options/difficulty).
Code Flow: ontology_loader.py parses OWL → Matches questions to countries → Builds UI data. Changes in Protégé reflect on reload (no recompilation needed).

Extending the Project

Add Questions: Edit generate_owl.py data list → Regenerate OWL.
New Features: Integrate ML (scikit-learn for adaptive paths) or voice (pyttsx3).
Multi-Domain: Extend OWL for Math/Chemistry; add domain selector in UI.

Contributing

Fork the repo.
Create a branch (git checkout -b feature/xyz).
Commit changes (git commit -m "Add feature").
Push (git push origin feature/xyz).
Open PR.

Issues/PRs welcome!
License
MIT License. See LICENSE for details.
