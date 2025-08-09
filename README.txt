

Fuzzy Student System 2

Project Description

Fuzzy Student System 2 is a cross-platform application that predicts and visualizes student performance using fuzzy logic.
Users input three parameters—Attendance, Assignments, and Participation scores (each from 0–100%)—and the system evaluates the likely performance, giving a score, a label (Low, Medium, High), and a chart visualizing the fuzzy logic process.
The application is built with Python, Tkinter (for GUI), Matplotlib (for charts), and scikit-fuzzy (for fuzzy logic).

⸻

What’s in This Zip
	•	main.py — The fuzzy logic calculation engine.
	•	gui.py — The graphical user interface (GUI) you will use.
	•	README.txt — (this file)
	•	(Optionally) requirements.txt — All needed Python libraries.

⸻

How to Use (Windows)

1. Prerequisites

You will need Python 3.x (any recent version, e.g. 3.8, 3.9, 3.10+) installed.

How to check:
	•	Open the Start menu and type cmd to open Command Prompt.
	•	Type:

python --version

	•	If it shows a version number (like Python 3.11.6), you’re good!
	•	If you get an error, download and install Python from python.org.

⸻

2. Install Required Libraries

You need a few libraries. Only do this the first time.

In Command Prompt, type:

pip install numpy matplotlib scikit-fuzzy

If you see “Requirement already satisfied,” that means you already have it.

⸻

3. Unzip and Open the Project Folder
	•	Unzip the downloaded file anywhere (e.g., Desktop or Documents).
	•	You should see gui.py and main.py in the same folder.

⸻

4. Run the Program

In Command Prompt, navigate to the project folder.
If it’s on Desktop, you can do:

cd Desktop\FuzzyStudentSystem2

(Change the folder name if needed.)

Then run:

python gui.py

(If that gives an error, try python3 gui.py instead.)

⸻

5. Using the App
	1.	A window opens:
“Fuzzy Student Performance Evaluation” at the top.
	2.	Set values:
Use the sliders for Attendance (%), Assignments (%), Participation (%).
(All range from 0 to 100.)
	3.	Click “Evaluate Performance”
	•	See the result (“Performance: Low/Medium/High” and a numeric score).
	•	Below, a colorful chart shows the fuzzy logic output and membership functions.
	4.	Try different values to see how the performance changes.

⸻

6. Troubleshooting
	•	If you see an error like “No module named ‘skfuzzy’,”
run:

pip install scikit-fuzzy


	•	If you see “No module named ‘tkinter’,”
install Python from python.org and select “Add Python to PATH” during installation.
	•	If you get “name ‘fuzz’ is not defined”, make sure both main.py and gui.py have import skfuzzy as fuzz at the top.
	•	For any other error, read the error message, or ask a groupmate for help.

⸻

7. Exiting
	•	Click the X at the top right of the window, or press Alt+F4.

⸻

