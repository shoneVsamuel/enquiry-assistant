from fpdf import FPDF

pdf = FPDF()
pdf.add_page()
pdf.set_font("Arial", size=12)

content = """
COURSE CATALOG - BRIGHTPATH ACADEMY

1. Python Full Stack Development
   Duration: 6 months
   Fee: Rs. 25,000
   Eligibility: Any graduate
   Description: Covers Python, Django, REST APIs, React, and PostgreSQL.

2. Data Science and Machine Learning
   Duration: 4 months
   Fee: Rs. 20,000
   Eligibility: Math or CS background preferred
   Description: Covers NumPy, Pandas, Scikit-learn, and model deployment.

3. AI and Large Language Models
   Duration: 3 months
   Fee: Rs. 18,000
   Eligibility: Basic Python knowledge
   Description: Covers LangChain, RAG pipelines, Gemini API, and prompt engineering.

4. Web Development Bootcamp
   Duration: 2 months
   Fee: Rs. 10,000
   Eligibility: No prior experience needed
   Description: Covers HTML, CSS, JavaScript, and React basics.

Admissions open every month. Contact us at admissions@brightpath.com
Office hours: Mon-Sat, 9am to 6pm
"""

for line in content.strip().split("\n"):
    pdf.cell(200, 10, txt=line, ln=True)

pdf.output("../data/course_catalog.pdf")
print("PDF created successfully.")