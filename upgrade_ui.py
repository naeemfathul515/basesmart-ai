from pathlib import Path
from datetime import datetime
import re
import shutil


BASE_DIR = Path(__file__).resolve().parent

TEMPLATES = BASE_DIR / "templates"

CSS_FOLDER = BASE_DIR / "static" / "css"


# =========================================
# NAVIGATION BAR
# =========================================

navigation = """
<nav class="site-navigation" aria-label="Main navigation">

    <div class="nav-inner">

        <a href="/" class="brand">
            BaseSmart <span>AI</span>
        </a>

        <div class="nav-links">

            {% for path, label in [
                ('/', 'Converter'),
                ('/simulator', 'Digital World'),
                ('/quiz', 'Quiz'),
                ('/ai', 'AI Assistant'),
                ('/dashboard', 'Dashboard'),
                ('/learn', 'Learn')
            ] %}

            <a href="{{ path }}"
               class="{{ 'active' if request.path == path else '' }}"
               {% if request.path == path %}
               aria-current="page"
               {% endif %}>

                {{ label }}

            </a>

            {% endfor %}

        </div>

    </div>

</nav>
"""


# =========================================
# FINAL WEBSITE DESIGN
# =========================================

final_css = """
body {
    background: radial-gradient(
        ellipse at top,
        #172554 0%,
        #0B1120 45%
    );
    min-height: 100vh;
    font-family: 'Segoe UI', Arial, sans-serif;
    color: #E2E8F0;
}

.site-navigation {
    position: sticky;
    top: 0;
    z-index: 100;
    background: rgba(11, 17, 32, 0.96);
    border-bottom: 1px solid #334155;
    backdrop-filter: blur(15px);
}

.nav-inner {
    max-width: 1400px;
    margin: auto;
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 20px;
    padding: 18px 30px;
}

.brand {
    font-size: 24px;
    color: white;
    font-weight: 800;
    text-decoration: none;
    white-space: nowrap;
}

.brand span {
    color: #38BDF8;
}

.nav-links {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 8px;
}

.nav-links a {
    color: #94A3B8;
    text-decoration: none;
    font-size: 14px;
    font-weight: 600;
    padding: 11px 14px;
    border-radius: 8px;
    transition: 0.2s;
}

.nav-links a:hover {
    color: white;
    background: #1E293B;
}

.nav-links a.active {
    color: #38BDF8;
    background: #172554;
    box-shadow: inset 0 0 0 1px #334E87;
}

.container {
    max-width: 1200px;
    padding-top: 35px;
}

.hero {
    padding: 25px 0;
}

.hero h1 {
    font-size: clamp(36px, 5vw, 56px);
    line-height: 1.15;
    letter-spacing: -1.5px;
    color: #38BDF8;
    margin: 20px 0;
}

.hero p {
    max-width: 700px;
    margin-left: auto;
    margin-right: auto;
}

.converter-box,
.solution-box,
.detector-box,
.simulator-card,
.quiz-box,
.ai-box,
.dashboard-panel,
.stat-card {
    background: #111C30;
    border-color: #334155;
    box-shadow: 0 10px 35px rgba(0, 0, 0, 0.18);
}

.card {
    background: #111C30;
    border-top: 3px solid #38BDF8;
}

.card:nth-child(2) {
    border-top-color: #8B5CF6;
}

.card:nth-child(3) {
    border-top-color: #22C55E;
}

.card:nth-child(4) {
    border-top-color: #F59E0B;
}

.card:hover,
.stat-card:hover {
    border-color: #38BDF8;
}

input,
select,
button {
    font-family: inherit;
}

a:focus-visible,
button:focus-visible {
    outline: 3px solid #38BDF8;
    outline-offset: 3px;
}

footer {
    border-top: 1px solid #334155;
}

.learn-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 25px;
    margin-top: 30px;
}

.learn-panel {
    background: #111C30;
    border: 1px solid #334155;
    padding: 30px;
    border-radius: 18px;
    text-align: left;
    min-width: 0;
}

.learn-panel h2,
.learn-panel h3 {
    color: #38BDF8;
}

.learn-panel.full {
    grid-column: 1 / -1;
}

.learn-panel li {
    line-height: 1.8;
    margin-bottom: 8px;
    color: #CBD5E1;
}

.math-example {
    background: #0B1120;
    border-left: 4px solid #8B5CF6;
    padding: 20px;
    border-radius: 8px;
    line-height: 1.8;
    overflow-wrap: anywhere;
}

@media (max-width: 900px) {

    .nav-inner {
        justify-content: center;
        padding: 16px;
    }

    .nav-links {
        justify-content: center;
    }

    .learn-grid {
        grid-template-columns: minmax(0, 1fr);
    }

}

@media (max-width: 600px) {

    .site-navigation {
        position: static;
    }

    .nav-inner {
        gap: 12px;
        padding: 15px 10px;
    }

    .nav-links {
        gap: 5px;
    }

    .nav-links a {
        padding: 9px 10px;
        font-size: 12px;
    }

    .brand {
        font-size: 22px;
    }

    .hero h1 {
        font-size: 36px;
    }

    .learn-panel {
        padding: 20px;
    }

}
"""


# =========================================
# LEARNING NOTES PAGE
# =========================================

learn_page = """
<!DOCTYPE html>
<html lang="en">

<head>

    <meta charset="UTF-8">

    <meta name="viewport"
          content="width=device-width, initial-scale=1.0">

    <title>Learning Notes | BaseSmart AI</title>

    <link rel="stylesheet"
          href="{{ url_for('static', filename='css/style.css') }}">

    <link rel="stylesheet"
          href="{{ url_for('static', filename='css/final_ui.css') }}">

</head>

<body>

{% include 'navigation.html' %}

<div class="container">

    <header class="hero">

        <h1>Learning Notes</h1>

        <p>
            Understand number bases and discover
            their applications in digital technology.
        </p>

    </header>

    <div class="learn-grid">

        <section class="learn-panel full">

            <h2>Introduction to Number Bases</h2>

            <p>
                A number base determines which digits
                are used to represent a number and
                the value of each digit's position.
            </p>

            <div class="table-wrapper">

                <table>

                    <thead>

                        <tr>

                            <th>Number System</th>
                            <th>Base</th>
                            <th>Valid Digits</th>
                            <th>Example</th>

                        </tr>

                    </thead>

                    <tbody>

                        <tr>
                            <td>Binary</td>
                            <td>2</td>
                            <td>0–1</td>
                            <td>1010</td>
                        </tr>

                        <tr>
                            <td>Octal</td>
                            <td>8</td>
                            <td>0–7</td>
                            <td>12</td>
                        </tr>

                        <tr>
                            <td>Decimal</td>
                            <td>10</td>
                            <td>0–9</td>
                            <td>10</td>
                        </tr>

                        <tr>
                            <td>Hexadecimal</td>
                            <td>16</td>
                            <td>0–9, A–F</td>
                            <td>A</td>
                        </tr>

                    </tbody>

                </table>

            </div>

        </section>


        <section class="learn-panel">

            <h2>Convert to Decimal</h2>

            <p>
                Multiply each digit by its place value
                and add all the values together.
            </p>

            <div class="math-example">

                1011<sub>2</sub>

                = (1 × 2<sup>3</sup>)
                + (0 × 2<sup>2</sup>)
                + (1 × 2<sup>1</sup>)
                + (1 × 2<sup>0</sup>)

                <br><br>

                = 8 + 0 + 2 + 1

                <br><br>

                = <strong>11<sub>10</sub></strong>

            </div>

        </section>


        <section class="learn-panel">

            <h2>Convert from Decimal</h2>

            <p>
                Divide repeatedly by the target base.
                Read the remainders from bottom to top.
            </p>

            <div class="math-example">

                25 ÷ 2 = 12 remainder 1<br>

                12 ÷ 2 = 6 remainder 0<br>

                6 ÷ 2 = 3 remainder 0<br>

                3 ÷ 2 = 1 remainder 1<br>

                1 ÷ 2 = 0 remainder 1

                <br><br>

                Answer:

                <strong>11001<sub>2</sub></strong>

            </div>

        </section>


        <section class="learn-panel">

            <h2>Real-Life Applications</h2>

            <ul>

                <li>
                    Binary represents digital information.
                </li>

                <li>
                    Computers use binary to process data.
                </li>

                <li>
                    Hexadecimal represents digital colours.
                </li>

                <li>
                    Text can be encoded into binary bytes.
                </li>

                <li>
                    Octal provides a shorter
                    representation of binary values.
                </li>

            </ul>

        </section>


        <section class="learn-panel">

            <h2>Artificial Intelligence</h2>

            <p>
                BaseSmart AI uses supervised
                Machine Learning with a
                Decision Tree Classifier.
            </p>

            <h3>AI Inputs</h3>

            <ul>

                <li>Quiz difficulty</li>

                <li>Answer accuracy</li>

                <li>Average response time</li>

            </ul>

            <h3>AI Output</h3>

            <p>
                Recommended Beginner, Intermediate
                or Advanced learning level.
            </p>

        </section>


        <section class="learn-panel full">

            <h2>About This Project</h2>

            <p>

                <strong>Project:</strong>

                BaseSmart AI – Intelligent
                Number Base Converter

            </p>

            <p>

                <strong>Mathematics Topic:</strong>

                Number Bases

            </p>

            <p>

                <strong>Course:</strong>

                BNR28402 – Introduction to
                Artificial Intelligence

            </p>

            <p>

                <strong>University:</strong>

                Universiti Tun Hussein Onn Malaysia

            </p>

            <p>

                <strong>Project Objective:</strong>

                To help secondary school students
                understand number bases through
                mathematical conversions, digital
                simulations and Machine Learning
                recommendations.

            </p>

            <h3>Project Limitations</h3>

            <ul>

                <li>
                    The converter supports non-negative
                    whole numbers in four number bases.
                </li>

                <li>
                    The AI model uses 500 synthetic
                    student performance records.
                </li>

                <li>
                    AI recommendations are not a formal
                    assessment of student ability.
                </li>

                <li>
                    Quiz history is stored locally
                    in the user's browser.
                </li>

            </ul>

        </section>

    </div>

    <footer>

        <h3>BaseSmart AI</h3>

        <p>
            Discovering Everyday Mathematics
            Through AI-Powered Applications
        </p>

        <p>BNR28402 | UTHM</p>

    </footer>

</div>

</body>

</html>
"""


# =========================================
# EXISTING WEBSITE PAGES
# =========================================

pages = [

    "index.html",

    "simulator.html",

    "quiz.html",

    "ai.html",

    "dashboard.html"

]


include_tag = "{% include 'navigation.html' %}"


css_tag = """
<link rel="stylesheet"
      href="{{ url_for('static', filename='css/final_ui.css') }}">
"""


updates = {}


# =========================================
# UPDATE EXISTING WEBSITE PAGES
# =========================================

for page in pages:

    file_path = TEMPLATES / page

    html = file_path.read_text(
        encoding="utf-8-sig"
    )


    # Remove previous navigation menus

    html = re.sub(

        r'<nav\b[^>]*class="navigation"[^>]*>.*?</nav>',

        "",

        html,

        flags=re.DOTALL | re.IGNORECASE

    )


    # Remove simulator back button

    html = re.sub(

        r'<a\b[^>]*class="back-link"[^>]*>.*?</a>',

        "",

        html,

        flags=re.DOTALL | re.IGNORECASE

    )


    # Prevent duplicate navigation

    html = html.replace(
        include_tag,
        ""
    )

    html = html.replace(
        css_tag,
        ""
    )


    # Check HTML structure

    if "</head>" not in html:

        raise ValueError(
            f"Missing head section: {page}"
        )

    if not re.search(r"<body[^>]*>", html):

        raise ValueError(
            f"Missing body section: {page}"
        )


    # Add final stylesheet

    html = html.replace(

        "</head>",

        css_tag + "\n</head>",

        1

    )


    # Add shared navigation

    html = re.sub(

        r"<body[^>]*>",

        lambda match:
            match.group(0)
            + "\n"
            + include_tag
            + "\n",

        html,

        count=1

    )


    updates[file_path] = html


# =========================================
# CREATE NEW WEBSITE FILES
# =========================================

updates[
    TEMPLATES / "navigation.html"
] = navigation

updates[
    TEMPLATES / "learn.html"
] = learn_page

updates[
    CSS_FOLDER / "final_ui.css"
] = final_css


# =========================================
# UPDATE FLASK ROUTES
# =========================================

app_path = BASE_DIR / "app.py"

app_code = app_path.read_text(
    encoding="utf-8-sig"
)


new_route = '''

@app.route("/learn")
def learn():

    return render_template("learn.html")


'''


if '@app.route("/learn")' not in app_code:

    main_marker = 'if __name__ == "__main__":'

    if main_marker not in app_code:

        raise ValueError(
            "Cannot locate Flask main section."
        )

    app_code = app_code.replace(

        main_marker,

        new_route + main_marker,

        1

    )


# Check Python syntax

compile(
    app_code,
    str(app_path),
    "exec"
)


updates[app_path] = app_code


# =========================================
# BACKUP ORIGINAL WEBSITE FILES
# =========================================

timestamp = datetime.now().strftime(
    "%Y%m%d-%H%M%S-%f"
)

backup_folder = (

    BASE_DIR

    / ".ui_backup"

    / timestamp

)


for path in updates:

    if path.exists():

        destination = (

            backup_folder

            / path.relative_to(BASE_DIR)

        )

        destination.parent.mkdir(

            parents=True,

            exist_ok=True

        )

        shutil.copy2(

            path,

            destination

        )


# =========================================
# SAVE UPDATED WEBSITE FILES
# =========================================

for path, content in updates.items():

    path.parent.mkdir(

        parents=True,

        exist_ok=True

    )

    path.write_text(

        content,

        encoding="utf-8"

    )

    print(

        "Updated:",

        path.relative_to(BASE_DIR)

    )


# =========================================
# COMPLETION MESSAGE
# =========================================

print("\n" + "=" * 50)

print("BASESMART AI - UI UPGRADE COMPLETED")

print("=" * 50)

print("\nShared navigation added.")

print("Responsive design updated.")

print("Learning Notes page created.")

print(f"\nBackup location:\n{backup_folder}")

print("\nRun python app.py to open your website.")