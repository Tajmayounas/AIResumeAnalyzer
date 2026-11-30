
import re


# =====================================================
# UNIVERSAL SKILL DATABASE
# Skills are grouped by industry / job sector.
# =====================================================

SECTOR_SKILLS = {

    # 1. IT AND SOFTWARE DEVELOPMENT
    "IT & Software": {
        "Python": ["python"],
        "Java": ["java"],
        "JavaScript": ["javascript", "js"],
        "TypeScript": ["typescript"],
        "C": ["c programming", "c language"],
        "C++": ["c++", "cpp"],
        "C#": ["c#", "c sharp"],
        ".NET": [".net", "dotnet"],
        "Django": ["django"],
        "Flask": ["flask"],
        "FastAPI": ["fastapi"],
        "React": ["react", "reactjs"],
        "Angular": ["angular"],
        "Vue.js": ["vue", "vuejs", "vue.js"],
        "Node.js": ["node", "nodejs", "node.js"],
        "HTML": ["html", "html5"],
        "CSS": ["css", "css3"],
        "Bootstrap": ["bootstrap"],
        "Tailwind CSS": ["tailwind", "tailwind css"],
        "REST API": ["rest api", "restful api"],
        "GraphQL": ["graphql"],
        "Git": ["git"],
        "GitHub": ["github"],
        "Docker": ["docker"],
        "Kubernetes": ["kubernetes", "k8s"],
        "Linux": ["linux"],
        "AWS": ["aws", "amazon web services"],
        "Microsoft Azure": ["azure", "microsoft azure"],
        "Google Cloud": ["google cloud", "gcp"],
        "MySQL": ["mysql"],
        "PostgreSQL": ["postgresql", "postgres"],
        "MongoDB": ["mongodb"],
        "Redis": ["redis"],
        "Oracle Database": ["oracle database"],
        "Software Testing": ["software testing"],
        "Selenium": ["selenium"],
        "Agile": ["agile methodology"],
        "Scrum": ["scrum"],
    },

    # 2. DATA SCIENCE AND ARTIFICIAL INTELLIGENCE
    "Data Science & AI": {
        "Machine Learning": ["machine learning", "ml"],
        "Deep Learning": ["deep learning"],
        "Artificial Intelligence": ["artificial intelligence", "ai"],
        "Natural Language Processing": ["natural language processing", "nlp"],
        "Computer Vision": ["computer vision"],
        "Generative AI": ["generative ai", "gen ai"],
        "Large Language Models": ["large language models", "llm", "llms"],
        "Prompt Engineering": ["prompt engineering"],
        "TensorFlow": ["tensorflow"],
        "PyTorch": ["pytorch"],
        "Scikit-learn": ["scikit-learn", "sklearn"],
        "Pandas": ["pandas"],
        "NumPy": ["numpy"],
        "Matplotlib": ["matplotlib"],
        "Power BI": ["power bi"],
        "Tableau": ["tableau"],
        "Statistics": ["statistics", "statistical analysis"],
        "Data Analysis": ["data analysis", "data analytics"],
        "Data Visualization": ["data visualization"],
        "Data Cleaning": ["data cleaning", "data preprocessing"],
        "Big Data": ["big data"],
        "Apache Spark": ["apache spark", "spark"],
        "Hadoop": ["hadoop"],
        "SQL": ["sql", "structured query language"],
    },

    # 3. HEALTHCARE AND MEDICAL
    "Healthcare & Medical": {
        "Patient Care": ["patient care"],
        "Patient Assessment": ["patient assessment"],
        "Clinical Research": ["clinical research"],
        "Clinical Documentation": ["clinical documentation"],
        "Medical Terminology": ["medical terminology"],
        "Nursing": ["nursing"],
        "First Aid": ["first aid"],
        "CPR": ["cpr", "cardiopulmonary resuscitation"],
        "Vital Signs Monitoring": ["vital signs monitoring", "vital signs"],
        "Medication Administration": ["medication administration"],
        "Patient Monitoring": ["patient monitoring"],
        "Healthcare Management": ["healthcare management"],
        "Medical Coding": ["medical coding"],
        "Medical Billing": ["medical billing"],
        "Electronic Health Records": ["electronic health records", "ehr"],
        "Laboratory Testing": ["laboratory testing"],
        "Phlebotomy": ["phlebotomy"],
        "Radiology": ["radiology"],
        "Diagnostic Imaging": ["diagnostic imaging"],
        "Infection Control": ["infection control"],
        "Public Health": ["public health"],
        "Physiotherapy": ["physiotherapy", "physical therapy"],
    },

    # 4. BANKING AND FINANCE
    "Banking & Finance": {
        "Financial Analysis": ["financial analysis"],
        "Financial Reporting": ["financial reporting"],
        "Financial Planning": ["financial planning"],
        "Budgeting": ["budgeting", "budget preparation"],
        "Forecasting": ["financial forecasting", "forecasting"],
        "Risk Management": ["risk management"],
        "Credit Analysis": ["credit analysis"],
        "Credit Risk Assessment": ["credit risk assessment"],
        "Investment Analysis": ["investment analysis"],
        "Portfolio Management": ["portfolio management"],
        "Banking Operations": ["banking operations"],
        "Loan Processing": ["loan processing"],
        "KYC": ["kyc", "know your customer"],
        "AML Compliance": ["aml", "anti money laundering"],
        "Auditing": ["auditing", "audit"],
        "Taxation": ["taxation", "tax planning"],
        "Microsoft Excel": ["excel", "ms excel", "microsoft excel"],
        "Financial Modeling": ["financial modeling", "financial modelling"],
        "Cash Flow Management": ["cash flow management"],
        "Accounts Payable": ["accounts payable"],
        "Accounts Receivable": ["accounts receivable"],
    },

    # 5. ACCOUNTING
    "Accounting": {
        "Bookkeeping": ["bookkeeping"],
        "General Ledger": ["general ledger"],
        "Bank Reconciliation": ["bank reconciliation"],
        "Payroll Processing": ["payroll processing"],
        "Tally": ["tally", "tally erp"],
        "QuickBooks": ["quickbooks"],
        "SAP": ["sap"],
        "GST": ["gst", "goods and services tax"],
        "Income Tax": ["income tax"],
        "Balance Sheet Preparation": ["balance sheet preparation"],
        "Profit and Loss Reporting": ["profit and loss", "p&l"],
        "Cost Accounting": ["cost accounting"],
    },

    # 6. MARKETING AND SALES
    "Marketing & Sales": {
        "Digital Marketing": ["digital marketing"],
        "Search Engine Optimization": ["search engine optimization", "seo"],
        "Search Engine Marketing": ["search engine marketing", "sem"],
        "Social Media Marketing": ["social media marketing"],
        "Content Marketing": ["content marketing"],
        "Email Marketing": ["email marketing"],
        "Google Analytics": ["google analytics", "ga4"],
        "Google Ads": ["google ads"],
        "Meta Ads": ["meta ads", "facebook ads"],
        "Lead Generation": ["lead generation"],
        "Sales Strategy": ["sales strategy"],
        "Sales Management": ["sales management"],
        "Customer Relationship Management": ["customer relationship management", "crm"],
        "Market Research": ["market research"],
        "Brand Management": ["brand management"],
        "Copywriting": ["copywriting"],
        "Affiliate Marketing": ["affiliate marketing"],
        "Conversion Rate Optimization": ["conversion rate optimization", "cro"],
        "Salesforce": ["salesforce"],
    },

    # 7. HUMAN RESOURCES
    "Human Resources": {
        "Recruitment": ["recruitment"],
        "Talent Acquisition": ["talent acquisition"],
        "Employee Relations": ["employee relations"],
        "Employee Engagement": ["employee engagement"],
        "Performance Management": ["performance management"],
        "HR Operations": ["hr operations"],
        "HR Management": ["human resource management", "hr management"],
        "Onboarding": ["employee onboarding", "onboarding"],
        "Training and Development": ["training and development"],
        "Payroll Management": ["payroll management"],
        "HR Analytics": ["hr analytics"],
        "Workforce Planning": ["workforce planning"],
        "Labor Law Compliance": ["labor law compliance"],
    },

    # 8. EDUCATION AND TEACHING
    "Education": {
        "Teaching": ["teaching"],
        "Lesson Planning": ["lesson planning"],
        "Curriculum Development": ["curriculum development"],
        "Classroom Management": ["classroom management"],
        "Student Assessment": ["student assessment"],
        "Educational Technology": ["educational technology"],
        "Online Teaching": ["online teaching"],
        "Instructional Design": ["instructional design"],
        "Academic Research": ["academic research"],
        "Special Education": ["special education"],
        "Learning Management Systems": ["learning management systems", "lms"],
    },

    # 9. MECHANICAL AND CIVIL ENGINEERING
    "Mechanical & Civil Engineering": {
        "AutoCAD": ["autocad"],
        "SolidWorks": ["solidworks"],
        "CATIA": ["catia"],
        "Creo": ["creo"],
        "Revit": ["revit"],
        "STAAD Pro": ["staad pro", "staad"],
        "Structural Design": ["structural design"],
        "Structural Analysis": ["structural analysis"],
        "Quantity Surveying": ["quantity surveying"],
        "Construction Management": ["construction management"],
        "Project Estimation": ["project estimation"],
        "HVAC": ["hvac"],
        "Thermodynamics": ["thermodynamics"],
        "Fluid Mechanics": ["fluid mechanics"],
        "Finite Element Analysis": ["finite element analysis", "fea"],
        "Manufacturing Processes": ["manufacturing processes"],
        "Product Design": ["product design"],
        "Quality Control": ["quality control"],
        "Geotechnical Engineering": ["geotechnical engineering"],
    },

    # 10. ELECTRICAL AND ELECTRONICS
    "Electrical & Electronics": {
        "Electrical Circuit Design": ["electrical circuit design"],
        "PLC Programming": ["plc programming"],
        "SCADA": ["scada"],
        "MATLAB": ["matlab"],
        "Simulink": ["simulink"],
        "Embedded Systems": ["embedded systems"],
        "Microcontrollers": ["microcontrollers"],
        "Arduino": ["arduino"],
        "Raspberry Pi": ["raspberry pi"],
        "PCB Design": ["pcb design"],
        "VLSI": ["vlsi"],
        "Verilog": ["verilog"],
        "VHDL": ["vhdl"],
        "Power Systems": ["power systems"],
        "Control Systems": ["control systems"],
        "Electrical Maintenance": ["electrical maintenance"],
    },

    # 11. MANUFACTURING AND OPERATIONS
    "Manufacturing & Operations": {
        "Production Planning": ["production planning"],
        "Production Management": ["production management"],
        "Lean Manufacturing": ["lean manufacturing"],
        "Six Sigma": ["six sigma"],
        "5S Methodology": ["5s methodology", "5s"],
        "Quality Assurance": ["quality assurance", "qa"],
        "Process Improvement": ["process improvement"],
        "Inventory Control": ["inventory control"],
        "Preventive Maintenance": ["preventive maintenance"],
        "Industrial Safety": ["industrial safety"],
        "Operations Management": ["operations management"],
        "Root Cause Analysis": ["root cause analysis"],
    },

    # 12. LOGISTICS AND SUPPLY CHAIN
    "Logistics & Supply Chain": {
        "Supply Chain Management": ["supply chain management"],
        "Logistics Management": ["logistics management"],
        "Warehouse Management": ["warehouse management"],
        "Procurement": ["procurement"],
        "Vendor Management": ["vendor management"],
        "Demand Planning": ["demand planning"],
        "Material Planning": ["material planning"],
        "Transportation Management": ["transportation management"],
        "Order Fulfillment": ["order fulfillment"],
        "Import and Export": ["import and export"],
    },

    # 13. DESIGN AND CREATIVE
    "Design & Creative": {
        "Graphic Design": ["graphic design"],
        "UI Design": ["ui design", "user interface design"],
        "UX Design": ["ux design", "user experience design"],
        "Figma": ["figma"],
        "Adobe Photoshop": ["adobe photoshop", "photoshop"],
        "Adobe Illustrator": ["adobe illustrator", "illustrator"],
        "Adobe Premiere Pro": ["adobe premiere pro", "premiere pro"],
        "Video Editing": ["video editing"],
        "Motion Graphics": ["motion graphics"],
        "3D Modeling": ["3d modeling", "3d modelling"],
        "Blender": ["blender"],
        "Typography": ["typography"],
        "Wireframing": ["wireframing"],
        "Prototyping": ["prototyping"],
    },

    # 14. HOSPITALITY AND TOURISM
    "Hospitality & Tourism": {
        "Hotel Management": ["hotel management"],
        "Front Office Operations": ["front office operations"],
        "Guest Relations": ["guest relations"],
        "Housekeeping": ["housekeeping"],
        "Food and Beverage Service": ["food and beverage service"],
        "Event Management": ["event management"],
        "Travel Planning": ["travel planning"],
        "Reservation Management": ["reservation management"],
        "Customer Service": ["customer service"],
        "Restaurant Management": ["restaurant management"],
    },

    # 15. AGRICULTURE AND ENVIRONMENT
    "Agriculture & Environment": {
        "Agricultural Management": ["agricultural management"],
        "Crop Management": ["crop management"],
        "Soil Science": ["soil science"],
        "Irrigation Management": ["irrigation management"],
        "Agronomy": ["agronomy"],
        "Organic Farming": ["organic farming"],
        "Pest Management": ["pest management"],
        "Environmental Management": ["environmental management"],
        "Environmental Impact Assessment": ["environmental impact assessment", "eia"],
        "Sustainability": ["sustainability"],
        "Waste Management": ["waste management"],
    },

    # 16. LEGAL AND COMPLIANCE
    "Legal & Compliance": {
        "Legal Research": ["legal research"],
        "Contract Management": ["contract management"],
        "Contract Drafting": ["contract drafting"],
        "Legal Documentation": ["legal documentation"],
        "Corporate Law": ["corporate law"],
        "Compliance Management": ["compliance management"],
        "Regulatory Compliance": ["regulatory compliance"],
        "Intellectual Property": ["intellectual property", "ip law"],
        "Litigation": ["litigation"],
        "Due Diligence": ["due diligence"],
    },

    # 17. SOFT SKILLS - COMMON TO ALL SECTORS
    "Soft Skills": {
        "Communication": ["communication", "verbal communication"],
        "Written Communication": ["written communication"],
        "Leadership": ["leadership"],
        "Teamwork": ["teamwork", "team work"],
        "Problem Solving": ["problem solving", "problem-solving"],
        "Critical Thinking": ["critical thinking"],
        "Time Management": ["time management"],
        "Adaptability": ["adaptability"],
        "Decision Making": ["decision making"],
        "Negotiation": ["negotiation"],
        "Conflict Resolution": ["conflict resolution"],
        "Attention to Detail": ["attention to detail"],
        "Creativity": ["creativity"],
        "Collaboration": ["collaboration"],
        "Analytical Thinking": ["analytical thinking"],
        "Project Management": ["project management"],
    },
}


# =====================================================
# BUILD SEARCHABLE SKILL ALIAS DATABASE
# =====================================================

SKILL_LOOKUP = {}

for sector, skills in SECTOR_SKILLS.items():

    for canonical_skill, aliases in skills.items():

        # Include canonical skill name as a searchable alias
        all_names = [canonical_skill] + aliases

        for name in all_names:

            normalized_name = name.strip().lower()

            # Keep the first canonical skill for duplicate aliases
            if normalized_name not in SKILL_LOOKUP:

                SKILL_LOOKUP[normalized_name] = {
                    "skill": canonical_skill,
                    "sector": sector
                }


# =====================================================
# EXTRACT SKILLS FROM RESUME OR JOB DESCRIPTION
# =====================================================

def extract_skills(text):

    if not text:
        return []

    text = text.lower()

    found_skills = []

    for alias, details in SKILL_LOOKUP.items():

        # Match complete words and phrases
        pattern = (
            r'(?<!\w)'
            + re.escape(alias)
            + r'(?!\w)'
        )

        if re.search(pattern, text):

            skill = details["skill"]

            if skill not in found_skills:

                found_skills.append(skill)

    return found_skills


# =====================================================
# EXTRACT SKILLS GROUPED BY SECTOR
# =====================================================

def extract_skills_by_sector(text):

    if not text:
        return {}

    text = text.lower()

    sector_results = {}

    for alias, details in SKILL_LOOKUP.items():

        pattern = (
            r'(?<!\w)'
            + re.escape(alias)
            + r'(?!\w)'
        )

        if re.search(pattern, text):

            sector = details["sector"]
            skill = details["skill"]

            if sector not in sector_results:

                sector_results[sector] = []

            if skill not in sector_results[sector]:

                sector_results[sector].append(skill)

    return sector_results
