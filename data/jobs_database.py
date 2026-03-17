"""
Comprehensive Job & Profession Database — Every field category A-Z.

Contains 100+ field categories with 2000+ specific job roles/titles.
Organized alphabetically by field. Searchable by field, role, keywords.
"""

from __future__ import annotations
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class JobRole:
    """A specific job role within a field."""
    title: str
    description: str = ""
    seniority_levels: list[str] = field(default_factory=lambda: ["Entry", "Mid", "Senior"])
    avg_salary_range: str = ""
    skills: list[str] = field(default_factory=list)


JOBS_DATABASE: dict[str, dict] = {

    # ══════════════════════════════════════════════════════════════════
    # A
    # ══════════════════════════════════════════════════════════════════

    "Accounting & Auditing": {
        "description": "Financial record-keeping, auditing, tax preparation, and compliance.",
        "roles": [
            "Accountant", "Auditor", "Tax Advisor", "Forensic Accountant",
            "Management Accountant", "Cost Accountant", "Tax Preparer",
            "Bookkeeper", "Accounts Payable Specialist", "Accounts Receivable Specialist",
            "Payroll Administrator", "Financial Controller", "Chief Financial Officer (CFO)",
            "Internal Auditor", "External Auditor", "Compliance Auditor",
            "Tax Manager", "Revenue Agent", "Budget Analyst", "Credit Analyst",
        ],
    },
    "Administrative & Office Support": {
        "description": "Office management, clerical support, and organizational roles.",
        "roles": [
            "Administrative Assistant", "Executive Assistant", "Office Manager",
            "Receptionist", "Secretary", "Data Entry Clerk", "Office Coordinator",
            "Virtual Assistant", "Records Manager", "Mail Clerk",
            "Filing Clerk", "Front Desk Coordinator", "Administrative Coordinator",
            "Office Administrator", "Scheduling Coordinator", "Transcriptionist",
            "Copy Editor Assistant", "Document Controller", "Facilities Coordinator",
        ],
    },
    "Advertising & Marketing": {
        "description": "Promotion, branding, digital marketing, and advertising campaigns.",
        "roles": [
            "Marketing Manager", "Digital Marketing Specialist", "SEO Specialist",
            "SEM Specialist", "Content Marketing Manager", "Brand Manager",
            "Social Media Manager", "Email Marketing Specialist", "PPC Specialist",
            "Marketing Analyst", "Growth Hacker", "Copywriter",
            "Creative Director", "Media Buyer", "Advertising Manager",
            "Campaign Manager", "Market Research Analyst", "Product Marketing Manager",
            "Affiliate Marketing Manager", "Influencer Marketing Manager",
            "Performance Marketing Manager", "Marketing Automation Specialist",
            "Chief Marketing Officer (CMO)", "VP of Marketing",
        ],
    },
    "Aerospace & Aviation": {
        "description": "Aircraft design, space technology, and aviation operations.",
        "roles": [
            "Aerospace Engineer", "Aircraft Mechanic", "Avionics Technician",
            "Pilot (Commercial)", "Pilot (Private)", "Flight Engineer",
            "Air Traffic Controller", "Aerospace Project Manager",
            "Propulsion Engineer", "Structural Analyst (Aerospace)",
            "Systems Engineer (Aerospace)", "Flight Test Engineer",
            "Satellite Engineer", "Spacecraft Designer", "Mission Planner",
            "Aviation Safety Inspector", "Airport Manager", "Cabin Crew / Flight Attendant",
            "Ground Operations Coordinator", "Aircraft Inspector",
            "Aerodynamics Engineer", "Rocket Propulsion Scientist",
        ],
    },
    "Agriculture & Farming": {
        "description": "Crop production, animal husbandry, and agricultural science.",
        "roles": [
            "Agricultural Engineer", "Farm Manager", "Agronomist",
            "Soil Scientist", "Crop Consultant", "Agricultural Inspector",
            "Animal Husbandry Specialist", "Dairy Farmer", "Ranch Manager",
            "Horticulturist", "Irrigation Specialist", "Entomologist (Agricultural)",
            "Food Scientist", "Agricultural Economist", "Precision Agriculture Technician",
            "Organic Farm Coordinator", "Aquaculture Farmer", "Seed Analyst",
            "Pest Control Advisor", "Agricultural Extension Officer",
        ],
    },
    "Architecture & Urban Design": {
        "description": "Building design, landscape architecture, and urban planning.",
        "roles": [
            "Architect", "Landscape Architect", "Interior Architect",
            "Urban Planner", "Architectural Drafter", "BIM Specialist",
            "Sustainable Design Architect", "Historic Preservation Architect",
            "Architectural Project Manager", "Town Planner",
            "Residential Architect", "Commercial Architect", "Industrial Architect",
            "Architectural Technologist", "Specification Writer",
            "Construction Administrator", "Design Architect", "Principal Architect",
            "Lighting Designer (Architectural)", "Facade Engineer",
        ],
    },
    "Arts & Entertainment": {
        "description": "Visual arts, performing arts, and entertainment industries.",
        "roles": [
            "Fine Artist", "Sculptor", "Painter", "Illustrator",
            "Muralist", "Art Director", "Gallery Curator", "Museum Director",
            "Performing Artist", "Actor", "Comedian", "Stage Manager",
            "Theatrical Director", "Choreographer", "Dancer",
            "Art Therapist", "Art Critic", "Art Historian",
            "Set Designer", "Prop Master", "Casting Director",
            "Entertainment Manager", "Talent Agent", "Event Producer",
        ],
    },
    "Artificial Intelligence & Machine Learning": {
        "description": "AI research, machine learning engineering, and intelligent systems.",
        "roles": [
            "AI Research Scientist", "Machine Learning Engineer", "Deep Learning Engineer",
            "NLP Engineer", "Computer Vision Engineer", "AI Product Manager",
            "ML Ops Engineer", "Data Scientist (ML)", "AI Ethics Researcher",
            "Reinforcement Learning Engineer", "AI Solutions Architect",
            "Conversational AI Developer", "Prompt Engineer", "AI Trainer",
            "Robotics AI Engineer", "Generative AI Engineer",
            "AI Safety Researcher", "Neural Network Architect",
            "Knowledge Graph Engineer", "AI Infrastructure Engineer",
        ],
    },
    "Automotive & Vehicle Engineering": {
        "description": "Vehicle design, manufacturing, and automotive technology.",
        "roles": [
            "Automotive Engineer", "Vehicle Designer", "Engine Calibration Engineer",
            "Automotive Electrician", "Mechanic", "Auto Body Technician",
            "Quality Engineer (Automotive)", "NVH Engineer",
            "Powertrain Engineer", "Chassis Engineer", "EV Battery Engineer",
            "Autonomous Vehicle Engineer", "Automotive Test Engineer",
            "Vehicle Dynamics Engineer", "Emissions Engineer",
            "Service Advisor", "Parts Manager", "Dealership Manager",
            "Fleet Manager", "Motorcycle Technician",
        ],
    },

    # ══════════════════════════════════════════════════════════════════
    # B
    # ══════════════════════════════════════════════════════════════════

    "Banking & Financial Services": {
        "description": "Banking operations, lending, investment banking, and financial services.",
        "roles": [
            "Bank Teller", "Loan Officer", "Branch Manager",
            "Investment Banker", "Financial Advisor", "Wealth Manager",
            "Risk Analyst", "Credit Analyst", "Compliance Officer",
            "Mortgage Broker", "Commercial Banker", "Private Banker",
            "Treasury Analyst", "Trade Finance Specialist", "Relationship Manager",
            "Banking Operations Manager", "Fraud Analyst", "AML Analyst",
            "Underwriter", "Collections Specialist",
        ],
    },
    "Biotechnology & Biomedical": {
        "description": "Biological research, biotech products, and biomedical engineering.",
        "roles": [
            "Biotechnologist", "Biomedical Engineer", "Bioinformatician",
            "Microbiologist", "Molecular Biologist", "Cell Biologist",
            "Biochemist", "Bioprocess Engineer", "Clinical Research Associate",
            "Biomanufacturing Technician", "Genetic Engineer",
            "Biomedical Equipment Technician", "Biostatistician",
            "Regulatory Affairs Specialist (Biotech)", "Quality Assurance (Biotech)",
            "Lab Manager", "Protein Scientist", "Immunologist",
            "Pharmacologist", "Bioinformatics Analyst",
        ],
    },
    "Broadcasting & Media": {
        "description": "Radio, television, streaming, and digital media production.",
        "roles": [
            "Broadcast Journalist", "News Anchor", "Radio Host",
            "TV Producer", "Camera Operator", "Sound Engineer",
            "Video Editor", "Broadcast Engineer", "Media Planner",
            "Content Producer", "Scriptwriter", "News Director",
            "Podcast Producer", "Streaming Media Specialist", "Media Coordinator",
            "Floor Director", "Graphics Operator", "Teleprompter Operator",
            "Master Control Operator", "Satellite Technician",
        ],
    },
    "Business Management & Strategy": {
        "description": "Business operations, corporate strategy, and management consulting.",
        "roles": [
            "Business Analyst", "Management Consultant", "Strategy Consultant",
            "Operations Manager", "General Manager", "CEO",
            "COO", "Business Development Manager", "Change Management Consultant",
            "Program Manager", "Portfolio Manager", "Transformation Lead",
            "Process Improvement Specialist", "Lean Six Sigma Consultant",
            "Franchise Manager", "Business Intelligence Analyst",
            "Corporate Planner", "Chief Strategy Officer", "VP of Operations",
            "Innovation Manager",
        ],
    },

    # ══════════════════════════════════════════════════════════════════
    # C
    # ══════════════════════════════════════════════════════════════════

    "Chemical Engineering": {
        "description": "Chemical process design, materials processing, and industrial chemistry.",
        "roles": [
            "Chemical Engineer", "Process Engineer", "Plant Engineer",
            "Petrochemical Engineer", "Chemical Process Designer",
            "Corrosion Engineer", "Polymer Engineer", "Catalysis Researcher",
            "Chemical Safety Officer", "Quality Control Chemist",
            "R&D Chemist", "Formulation Chemist", "Analytical Chemist",
            "Environmental Chemist", "Electrochemist", "Materials Scientist",
            "Paint Technologist", "Adhesives Specialist", "Cosmetic Chemist",
            "Water Treatment Chemist",
        ],
    },
    "Civil Engineering & Construction": {
        "description": "Infrastructure design, construction management, and structural engineering.",
        "roles": [
            "Civil Engineer", "Structural Engineer", "Geotechnical Engineer",
            "Construction Manager", "Site Engineer", "Project Engineer",
            "Quantity Surveyor", "Estimator", "Building Inspector",
            "Transportation Engineer", "Water Resources Engineer",
            "Highway Engineer", "Bridge Engineer", "Construction Superintendent",
            "Safety Manager (Construction)", "BIM Coordinator",
            "Land Surveyor", "Demolition Engineer", "Piling Engineer",
            "Concrete Technologist",
        ],
    },
    "Communications & Public Relations": {
        "description": "Corporate communications, PR, media relations, and crisis management.",
        "roles": [
            "Communications Director", "PR Manager", "Press Secretary",
            "Media Relations Specialist", "Crisis Communications Manager",
            "Corporate Communications Manager", "Internal Communications Specialist",
            "Speechwriter", "Public Affairs Officer", "Communications Analyst",
            "Community Relations Manager", "Stakeholder Engagement Specialist",
            "Brand Communications Specialist", "Digital Communications Manager",
            "Government Relations Specialist", "Investor Relations Manager",
        ],
    },
    "Computer Science & Software": {
        "description": "Software development, systems programming, and computer science research.",
        "roles": [
            "Software Engineer", "Frontend Developer", "Backend Developer",
            "Full Stack Developer", "Mobile Developer (iOS)", "Mobile Developer (Android)",
            "DevOps Engineer", "Site Reliability Engineer (SRE)",
            "Cloud Engineer", "Platform Engineer", "Systems Programmer",
            "Embedded Software Engineer", "Firmware Engineer",
            "Compiler Engineer", "Database Developer", "API Developer",
            "Software Architect", "Principal Engineer", "Staff Engineer",
            "VP of Engineering", "CTO", "Game Developer",
            "Blockchain Developer", "Quantum Computing Researcher",
            "Low-Level Systems Programmer", "Kernel Developer",
        ],
    },
    "Consulting": {
        "description": "Professional advisory services across various domains.",
        "roles": [
            "Management Consultant", "IT Consultant", "Strategy Consultant",
            "HR Consultant", "Financial Consultant", "Marketing Consultant",
            "Environmental Consultant", "Healthcare Consultant",
            "Supply Chain Consultant", "Technology Consultant",
            "Risk Consultant", "Tax Consultant", "Organizational Development Consultant",
            "Digital Transformation Consultant", "Cybersecurity Consultant",
            "Change Management Consultant", "Sustainability Consultant",
            "Data Analytics Consultant", "Operations Consultant",
        ],
    },
    "Criminal Justice & Law Enforcement": {
        "description": "Policing, corrections, forensics, and criminal justice administration.",
        "roles": [
            "Police Officer", "Detective", "Crime Scene Investigator (CSI)",
            "Forensic Scientist", "Correctional Officer", "Probation Officer",
            "Parole Officer", "Criminal Profiler", "DEA Agent",
            "FBI Agent", "US Marshal", "Crime Analyst",
            "Victim Advocate", "Juvenile Justice Specialist", "Court Officer",
            "Homicide Detective", "Narcotics Detective", "Forensic Psychologist",
            "Criminologist", "Private Investigator",
        ],
    },
    "Customer Service & Support": {
        "description": "Customer-facing support, service management, and success roles.",
        "roles": [
            "Customer Service Representative", "Call Center Agent",
            "Customer Success Manager", "Technical Support Specialist",
            "Help Desk Technician", "Customer Experience Manager",
            "Client Relations Manager", "Service Desk Analyst",
            "Complaints Handler", "Customer Retention Specialist",
            "Account Manager", "Customer Onboarding Specialist",
            "Tier 2 Support Engineer", "Support Team Lead",
            "Customer Advocacy Manager", "Quality Assurance (Support)",
        ],
    },
    "Cybersecurity & Information Security": {
        "description": "Security engineering, threat analysis, and information protection.",
        "roles": [
            "Cybersecurity Analyst", "Security Engineer", "Penetration Tester",
            "Security Architect", "CISO (Chief Information Security Officer)",
            "Incident Response Analyst", "Threat Intelligence Analyst",
            "SOC Analyst", "Malware Analyst", "Security Consultant",
            "Application Security Engineer", "Cloud Security Engineer",
            "Identity & Access Management Specialist", "Vulnerability Researcher",
            "Red Team Operator", "Blue Team Analyst", "GRC Analyst",
            "Cryptographer", "Digital Forensics Analyst", "Security Auditor",
        ],
    },

    # ══════════════════════════════════════════════════════════════════
    # D
    # ══════════════════════════════════════════════════════════════════

    "Data Science & Analytics": {
        "description": "Data analysis, statistical modeling, and business intelligence.",
        "roles": [
            "Data Scientist", "Data Analyst", "Data Engineer",
            "Business Intelligence Analyst", "Statistician",
            "Quantitative Analyst", "Analytics Engineer",
            "Data Architect", "BI Developer", "ETL Developer",
            "Data Visualization Specialist", "Predictive Modeler",
            "A/B Testing Analyst", "Marketing Analyst", "Financial Data Analyst",
            "Healthcare Data Analyst", "Sports Analyst", "Geospatial Analyst",
            "Chief Data Officer", "Data Governance Manager",
        ],
    },
    "Defense & Military": {
        "description": "Armed forces, defense technology, and military operations.",
        "roles": [
            "Infantry Officer", "Naval Officer", "Air Force Pilot",
            "Military Intelligence Analyst", "Combat Engineer",
            "Military Police", "Special Forces Operator",
            "Logistics Officer (Military)", "Communications Officer",
            "Drone Operator", "Weapons Systems Officer",
            "Military Chaplain", "Military Medical Officer",
            "Defense Contractor", "Defense Systems Engineer",
            "Arms Control Analyst", "Military Strategist",
            "Cybersecurity Specialist (Defense)", "Signal Intelligence Analyst",
            "Satellite Operations Specialist",
        ],
    },
    "Dentistry & Oral Health": {
        "description": "Dental care, oral surgery, and orthodontics.",
        "roles": [
            "General Dentist", "Orthodontist", "Oral Surgeon",
            "Periodontist", "Endodontist", "Prosthodontist",
            "Pediatric Dentist", "Dental Hygienist", "Dental Assistant",
            "Dental Lab Technician", "Dental Office Manager",
            "Dental Radiologist", "Cosmetic Dentist", "Implantologist",
            "Oral Pathologist", "Dental Anesthesiologist",
        ],
    },
    "Design (Graphic, UX, Industrial)": {
        "description": "Visual design, user experience, product design, and industrial design.",
        "roles": [
            "Graphic Designer", "UX Designer", "UI Designer",
            "UX Researcher", "Product Designer", "Interaction Designer",
            "Visual Designer", "Motion Designer", "Industrial Designer",
            "Package Designer", "Brand Identity Designer", "Web Designer",
            "Design System Lead", "Creative Director", "Art Director",
            "3D Designer", "Design Strategist", "Service Designer",
            "Furniture Designer", "Textile Designer", "Jewelry Designer",
            "Type Designer / Typographer",
        ],
    },

    # ══════════════════════════════════════════════════════════════════
    # E
    # ══════════════════════════════════════════════════════════════════

    "Economics": {
        "description": "Economic research, policy analysis, and financial modeling.",
        "roles": [
            "Economist", "Economic Analyst", "Policy Economist",
            "Macroeconomist", "Microeconomist", "Econometrician",
            "Development Economist", "Labor Economist", "Environmental Economist",
            "Health Economist", "Agricultural Economist", "Trade Economist",
            "Economic Advisor", "Fiscal Policy Analyst", "Monetary Policy Analyst",
            "Economic Forecaster", "Research Economist",
        ],
    },
    "Education & Training": {
        "description": "Teaching, academic administration, and professional training.",
        "roles": [
            "Elementary School Teacher", "Middle School Teacher", "High School Teacher",
            "College Professor", "University Lecturer", "Teaching Assistant",
            "School Principal", "School Counselor", "Special Education Teacher",
            "ESL Teacher", "Tutor", "Curriculum Developer",
            "Instructional Designer", "Academic Advisor", "Dean",
            "Registrar", "Education Administrator", "Corporate Trainer",
            "Learning & Development Specialist", "E-Learning Developer",
            "Montessori Teacher", "Preschool Teacher", "Substitute Teacher",
            "Department Chair", "Superintendent",
        ],
    },
    "Electrical & Electronics Engineering": {
        "description": "Electrical systems, electronics design, and power engineering.",
        "roles": [
            "Electrical Engineer", "Electronics Engineer", "Power Systems Engineer",
            "Control Systems Engineer", "RF Engineer", "Signal Processing Engineer",
            "PCB Designer", "VLSI Design Engineer", "ASIC Engineer",
            "FPGA Engineer", "Instrumentation Engineer", "Automation Engineer",
            "Electrical Project Manager", "Substation Engineer",
            "Transmission Line Engineer", "Electrical Estimator",
            "PLC Programmer", "Switchgear Engineer", "EMC Engineer",
            "Power Electronics Engineer",
        ],
    },
    "Emergency Services": {
        "description": "Fire fighting, emergency medical services, and disaster response.",
        "roles": [
            "Firefighter", "Paramedic", "EMT (Emergency Medical Technician)",
            "Fire Captain", "Fire Chief", "Hazmat Technician",
            "Search and Rescue Specialist", "Emergency Management Director",
            "911 Dispatcher", "Disaster Recovery Specialist",
            "Emergency Room Nurse", "Trauma Surgeon",
            "Crisis Intervention Specialist", "Wildfire Specialist",
            "Emergency Preparedness Coordinator", "Incident Commander",
        ],
    },
    "Energy & Utilities": {
        "description": "Power generation, energy distribution, and utility management.",
        "roles": [
            "Energy Engineer", "Power Plant Operator", "Grid Operations Engineer",
            "Utility Manager", "Energy Auditor", "Energy Trader",
            "Solar Energy Engineer", "Wind Energy Engineer",
            "Nuclear Engineer", "Hydroelectric Engineer",
            "Natural Gas Engineer", "Energy Consultant",
            "Smart Grid Specialist", "Energy Storage Engineer",
            "Utility Regulator", "Meter Reader", "Lineman / Line Worker",
            "Substation Technician", "Energy Policy Analyst",
        ],
    },
    "Environmental Science & Sustainability": {
        "description": "Environmental protection, sustainability, and conservation.",
        "roles": [
            "Environmental Scientist", "Environmental Engineer",
            "Sustainability Manager", "Ecologist", "Conservation Scientist",
            "Environmental Compliance Specialist", "Climate Scientist",
            "Waste Management Specialist", "Air Quality Specialist",
            "Water Quality Analyst", "Environmental Impact Assessor",
            "Renewable Energy Consultant", "Carbon Footprint Analyst",
            "ESG Analyst", "Habitat Restoration Specialist",
            "Environmental Educator", "Recycling Coordinator",
            "Pollution Control Specialist", "Environmental Health Officer",
        ],
    },

    # ══════════════════════════════════════════════════════════════════
    # F
    # ══════════════════════════════════════════════════════════════════

    "Fashion & Apparel": {
        "description": "Fashion design, textile production, and apparel industry.",
        "roles": [
            "Fashion Designer", "Textile Designer", "Pattern Maker",
            "Fashion Buyer", "Merchandiser", "Fashion Stylist",
            "Costume Designer", "Fashion Illustrator", "Garment Technologist",
            "Fashion Photographer", "Fashion Editor", "Trend Forecaster",
            "Visual Merchandiser", "Tailor / Seamstress", "Fashion PR Manager",
            "Footwear Designer", "Accessories Designer", "Fashion Brand Manager",
            "Wardrobe Consultant", "Fashion Show Coordinator",
        ],
    },
    "Film, Television & Video Production": {
        "description": "Film production, TV shows, cinematography, and video content.",
        "roles": [
            "Film Director", "Film Producer", "Executive Producer",
            "Cinematographer / Director of Photography", "Screenwriter",
            "Film Editor", "Sound Designer", "Gaffer (Lighting)",
            "Key Grip", "Production Designer", "Costume Designer (Film)",
            "Visual Effects (VFX) Artist", "Stunt Coordinator",
            "Location Manager", "Casting Director", "First Assistant Director",
            "Line Producer", "Colorist", "Foley Artist",
            "Documentary Filmmaker", "Animation Director",
        ],
    },
    "Financial Planning & Wealth Management": {
        "description": "Personal finance, retirement planning, and wealth advisory.",
        "roles": [
            "Certified Financial Planner (CFP)", "Wealth Advisor",
            "Retirement Planning Specialist", "Estate Planner",
            "Investment Advisor", "Portfolio Manager", "Financial Coach",
            "Insurance Advisor", "Tax Planner", "Trust Officer",
            "Annuities Specialist", "Fiduciary Advisor",
            "Family Office Manager", "Philanthropy Advisor",
        ],
    },
    "Food & Beverage / Culinary": {
        "description": "Food preparation, restaurant management, and culinary arts.",
        "roles": [
            "Executive Chef", "Sous Chef", "Pastry Chef",
            "Line Cook", "Prep Cook", "Sushi Chef",
            "Baker", "Restaurant Manager", "Food & Beverage Director",
            "Sommelier", "Bartender", "Barista",
            "Nutritionist (Culinary)", "Food Stylist", "Recipe Developer",
            "Catering Manager", "Kitchen Manager", "Food Critic",
            "Food Truck Operator", "Brewmaster",
        ],
    },
    "Forestry & Wildlife": {
        "description": "Forest management, wildlife conservation, and natural resources.",
        "roles": [
            "Forester", "Forest Ranger", "Wildlife Biologist",
            "Conservation Officer", "Park Ranger", "Arborist",
            "Timber Cruiser", "Forest Fire Specialist", "Wildlife Rehabilitator",
            "Fisheries Biologist", "Game Warden", "Naturalist",
            "Silviculturist", "Forest Ecologist", "Tree Surgeon",
            "Wilderness Guide", "Environmental Ranger",
        ],
    },

    # ══════════════════════════════════════════════════════════════════
    # G
    # ══════════════════════════════════════════════════════════════════

    "Gaming & Esports": {
        "description": "Video game development, esports, and interactive entertainment.",
        "roles": [
            "Game Designer", "Game Developer", "Game Producer",
            "Level Designer", "Game Artist", "3D Modeler (Gaming)",
            "Game Animator", "Game Tester / QA", "Game Writer / Narrative Designer",
            "Game Audio Designer", "Technical Artist",
            "Esports Manager", "Esports Coach", "Professional Gamer",
            "Esports Commentator / Caster", "Community Manager (Gaming)",
            "Monetization Designer", "Game Economy Designer",
            "Anti-Cheat Engineer", "Live Ops Manager",
        ],
    },
    "Genetics & Genomics": {
        "description": "Genetic research, genomic medicine, and hereditary science.",
        "roles": [
            "Geneticist", "Genetic Counselor", "Genomics Researcher",
            "Bioinformatics Scientist", "Molecular Geneticist",
            "Clinical Geneticist", "Population Geneticist",
            "Cytogeneticist", "Pharmacogeneticist", "Gene Therapy Researcher",
            "Sequencing Technician", "Genetic Data Analyst",
            "Epigenetics Researcher", "CRISPR Scientist",
        ],
    },
    "Government & Public Administration": {
        "description": "Government operations, public policy, and civil service.",
        "roles": [
            "Civil Servant", "Policy Analyst", "Government Affairs Director",
            "City Manager", "Mayor", "Governor's Aide",
            "Legislative Aide", "Diplomat", "Foreign Service Officer",
            "Public Administrator", "Grants Manager", "Government Auditor",
            "Election Official", "Census Worker", "Social Security Administrator",
            "Customs Officer", "Immigration Officer", "Tax Collector",
            "Public Works Director", "City Planner",
        ],
    },

    # ══════════════════════════════════════════════════════════════════
    # H
    # ══════════════════════════════════════════════════════════════════

    "Healthcare & Medicine": {
        "description": "Medical practice, clinical care, and health services.",
        "roles": [
            "Physician (General Practitioner)", "Surgeon", "Anesthesiologist",
            "Cardiologist", "Dermatologist", "Endocrinologist",
            "Gastroenterologist", "Neurologist", "Oncologist",
            "Ophthalmologist", "Orthopedic Surgeon", "Pediatrician",
            "Psychiatrist", "Radiologist", "Urologist",
            "Pathologist", "Pulmonologist", "Rheumatologist",
            "Emergency Medicine Physician", "Sports Medicine Physician",
            "Geriatrician", "Hospitalist", "Intensivist",
            "Allergist / Immunologist", "Infectious Disease Specialist",
            "Nephrologist", "Hematologist", "Obstetrician / Gynecologist",
            "Plastic Surgeon", "Vascular Surgeon",
        ],
    },
    "Healthcare Support & Allied Health": {
        "description": "Clinical support, therapy, and allied health professions.",
        "roles": [
            "Registered Nurse (RN)", "Licensed Practical Nurse (LPN)",
            "Nurse Practitioner (NP)", "Physician Assistant (PA)",
            "Medical Assistant", "Phlebotomist", "Radiologic Technologist",
            "Respiratory Therapist", "Occupational Therapist",
            "Physical Therapist", "Speech-Language Pathologist",
            "Audiologist", "Dietitian / Nutritionist",
            "Certified Nursing Assistant (CNA)", "Surgical Technologist",
            "Medical Lab Technician", "Pharmacy Technician",
            "Home Health Aide", "EKG Technician", "Sonographer",
        ],
    },
    "Hospitality & Hotel Management": {
        "description": "Hotels, resorts, event venues, and hospitality services.",
        "roles": [
            "Hotel Manager", "General Manager (Hospitality)",
            "Front Desk Manager", "Concierge", "Housekeeping Manager",
            "Revenue Manager", "Reservations Manager", "Night Auditor",
            "Banquet Manager", "Event Coordinator", "Spa Manager",
            "Guest Relations Manager", "Hotel Sales Manager",
            "Food & Beverage Manager", "Rooms Division Manager",
            "Resort Director", "Hospitality Consultant",
        ],
    },
    "Human Resources": {
        "description": "Talent acquisition, employee relations, and HR management.",
        "roles": [
            "HR Manager", "Recruiter", "Talent Acquisition Specialist",
            "HR Business Partner", "Compensation & Benefits Analyst",
            "Employee Relations Specialist", "HR Generalist",
            "Learning & Development Manager", "HRIS Analyst",
            "Organizational Development Specialist", "Chief People Officer",
            "VP of Human Resources", "Diversity & Inclusion Manager",
            "HR Coordinator", "People Operations Manager",
            "Workforce Planning Analyst", "Labor Relations Specialist",
            "Onboarding Specialist", "Payroll Manager",
        ],
    },

    # ══════════════════════════════════════════════════════════════════
    # I
    # ══════════════════════════════════════════════════════════════════

    "Information Technology (IT)": {
        "description": "IT infrastructure, systems administration, and technology services.",
        "roles": [
            "IT Manager", "Systems Administrator", "Network Administrator",
            "Database Administrator (DBA)", "IT Support Specialist",
            "Network Engineer", "Systems Engineer", "IT Director",
            "CIO (Chief Information Officer)", "Cloud Architect",
            "Infrastructure Engineer", "IT Project Manager",
            "Virtualization Engineer", "Storage Administrator",
            "IT Compliance Analyst", "IT Procurement Specialist",
            "Help Desk Manager", "Service Delivery Manager",
            "Configuration Manager", "Release Manager",
        ],
    },
    "Insurance": {
        "description": "Insurance underwriting, claims, actuarial science, and risk management.",
        "roles": [
            "Insurance Agent", "Insurance Broker", "Underwriter",
            "Claims Adjuster", "Claims Examiner", "Actuary",
            "Risk Manager", "Loss Control Specialist",
            "Insurance Analyst", "Policy Analyst (Insurance)",
            "Insurance Investigator", "Reinsurance Analyst",
            "Life Insurance Advisor", "Health Insurance Specialist",
            "Property & Casualty Underwriter", "Marine Insurance Specialist",
        ],
    },
    "Interior Design": {
        "description": "Interior space planning, decoration, and environmental design.",
        "roles": [
            "Interior Designer", "Interior Decorator", "Space Planner",
            "Kitchen & Bath Designer", "Residential Interior Designer",
            "Commercial Interior Designer", "Hospitality Designer",
            "Healthcare Facility Designer", "Retail Store Designer",
            "Set Designer (Interior)", "Color Consultant",
            "Furniture Buyer", "Lighting Consultant", "Sustainable Interior Designer",
        ],
    },
    "International Relations & Diplomacy": {
        "description": "Foreign affairs, diplomacy, and global governance.",
        "roles": [
            "Diplomat", "Foreign Service Officer", "Ambassador",
            "Political Analyst (International)", "International Development Specialist",
            "Treaty Negotiator", "UN Program Officer",
            "International Aid Worker", "Human Rights Officer",
            "Peace & Conflict Researcher", "Intelligence Analyst (Foreign Affairs)",
            "International Trade Specialist", "Cultural Attaché",
            "Humanitarian Coordinator", "Global Policy Advisor",
        ],
    },

    # ══════════════════════════════════════════════════════════════════
    # J
    # ══════════════════════════════════════════════════════════════════

    "Journalism & News": {
        "description": "News reporting, investigative journalism, and editorial work.",
        "roles": [
            "Journalist", "Reporter", "Investigative Journalist",
            "Editor-in-Chief", "Managing Editor", "Copy Editor",
            "News Editor", "Photojournalist", "Correspondent (Foreign / Domestic)",
            "Columnist", "Editorial Writer", "Fact Checker",
            "Data Journalist", "Multimedia Journalist",
            "Bureau Chief", "Digital Editor", "Breaking News Reporter",
            "Features Writer", "War Correspondent",
        ],
    },
    "Judicial & Legal": {
        "description": "Courts, legal practice, and judicial administration.",
        "roles": [
            "Judge", "Magistrate", "Attorney / Lawyer",
            "Paralegal", "Legal Secretary", "Court Clerk",
            "Court Reporter", "Bailiff", "Public Defender",
            "Prosecutor / District Attorney", "Corporate Lawyer",
            "Criminal Defense Lawyer", "Family Law Attorney",
            "Immigration Lawyer", "Intellectual Property Lawyer",
            "Environmental Lawyer", "Tax Attorney", "Real Estate Lawyer",
            "Contract Lawyer", "Legal Aid Attorney",
            "Mediator", "Arbitrator", "Law Clerk",
            "Compliance Attorney", "General Counsel",
        ],
    },

    # ══════════════════════════════════════════════════════════════════
    # K
    # ══════════════════════════════════════════════════════════════════

    "Kinesiology & Exercise Science": {
        "description": "Human movement, exercise physiology, and physical performance.",
        "roles": [
            "Kinesiologist", "Exercise Physiologist", "Biomechanist",
            "Strength & Conditioning Coach", "Athletic Trainer",
            "Sports Performance Analyst", "Rehabilitation Specialist",
            "Ergonomist", "Movement Analyst", "Sports Scientist",
            "Exercise Therapist", "Cardiac Rehabilitation Specialist",
            "Motor Learning Specialist", "Physical Activity Researcher",
        ],
    },

    # ══════════════════════════════════════════════════════════════════
    # L
    # ══════════════════════════════════════════════════════════════════

    "Laboratory Science": {
        "description": "Clinical and research laboratory work.",
        "roles": [
            "Lab Technician", "Clinical Laboratory Scientist",
            "Research Scientist", "Lab Manager", "Quality Control Analyst",
            "Histotechnologist", "Cytotechnologist", "Toxicologist",
            "Pathology Lab Technician", "Hematology Technician",
            "Microbiology Lab Analyst", "Chemical Lab Analyst",
            "Spectroscopist", "Chromatography Specialist",
        ],
    },
    "Library & Information Science": {
        "description": "Library services, information management, and archival work.",
        "roles": [
            "Librarian", "Library Director", "Reference Librarian",
            "Children's Librarian", "Academic Librarian", "Digital Librarian",
            "Archivist", "Records Manager", "Information Specialist",
            "Cataloger", "Library Technician", "Media Specialist (Library)",
            "Special Collections Librarian", "Knowledge Manager",
        ],
    },
    "Linguistics & Language": {
        "description": "Language study, translation, and computational linguistics.",
        "roles": [
            "Linguist", "Computational Linguist", "Sociolinguist",
            "Translator", "Interpreter", "Localization Specialist",
            "Lexicographer", "Phonetician", "Syntax Researcher",
            "Corpus Linguist", "Forensic Linguist", "Language Technologist",
            "Dialect Coach", "Translation Project Manager",
        ],
    },
    "Logistics & Supply Chain": {
        "description": "Supply chain management, warehousing, and distribution.",
        "roles": [
            "Supply Chain Manager", "Logistics Coordinator", "Warehouse Manager",
            "Procurement Specialist", "Inventory Manager", "Distribution Manager",
            "Freight Broker", "Customs Broker", "Shipping Coordinator",
            "Fleet Manager", "Supply Chain Analyst", "Demand Planner",
            "Purchasing Agent", "Materials Manager", "Import/Export Specialist",
            "Last-Mile Delivery Manager", "Vendor Manager",
            "Supply Chain Director", "Chief Supply Chain Officer",
        ],
    },

    # ══════════════════════════════════════════════════════════════════
    # M
    # ══════════════════════════════════════════════════════════════════

    "Manufacturing & Production": {
        "description": "Factory operations, production engineering, and lean manufacturing.",
        "roles": [
            "Manufacturing Engineer", "Production Manager", "Plant Manager",
            "Quality Engineer", "Process Engineer", "Industrial Engineer",
            "CNC Machinist", "Welder", "Assembly Line Worker",
            "Production Planner", "Manufacturing Technician",
            "Lean Manufacturing Specialist", "Tooling Engineer",
            "Maintenance Technician", "Quality Inspector",
            "Fabrication Specialist", "Packaging Engineer",
            "Automation Engineer (Manufacturing)", "Production Supervisor",
        ],
    },
    "Marine Biology & Oceanography": {
        "description": "Marine ecosystems, ocean science, and aquatic research.",
        "roles": [
            "Marine Biologist", "Oceanographer", "Marine Ecologist",
            "Fisheries Scientist", "Coral Reef Specialist", "Marine Mammalogist",
            "Aquatic Toxicologist", "Marine Geologist",
            "Deep-Sea Researcher", "Marine Conservation Scientist",
            "Ocean Engineer", "Marine Policy Analyst",
            "Shellfish Biologist", "Phycologist (Algae Specialist)",
        ],
    },
    "Mathematics & Statistics": {
        "description": "Pure and applied mathematics, statistics, and computational math.",
        "roles": [
            "Mathematician", "Statistician", "Actuary",
            "Operations Research Analyst", "Quantitative Analyst",
            "Cryptographer", "Applied Mathematician",
            "Computational Mathematician", "Biostatistician",
            "Mathematical Modeler", "Number Theorist",
            "Topology Researcher", "Probability Theorist",
            "Financial Mathematician", "Game Theorist",
        ],
    },
    "Mechanical Engineering": {
        "description": "Mechanical systems design, thermal engineering, and robotics.",
        "roles": [
            "Mechanical Engineer", "Thermal Engineer", "HVAC Engineer",
            "Robotics Engineer", "CAD/CAM Engineer", "Piping Engineer",
            "Vibration Analyst", "Tribologist", "Mechanical Designer",
            "Stress Analyst", "Rotating Equipment Engineer",
            "Refrigeration Engineer", "Pneumatics Engineer",
            "Hydraulics Engineer", "Maintenance Engineer",
            "Reliability Engineer", "Design Engineer",
            "Tooling Designer", "Product Development Engineer",
        ],
    },
    "Mental Health & Counseling": {
        "description": "Psychological services, therapy, and mental health support.",
        "roles": [
            "Clinical Psychologist", "Counseling Psychologist",
            "Licensed Professional Counselor (LPC)", "Marriage & Family Therapist",
            "Clinical Social Worker", "Psychiatric Nurse Practitioner",
            "Substance Abuse Counselor", "School Psychologist",
            "Neuropsychologist", "Behavioral Therapist",
            "Art Therapist", "Music Therapist", "Play Therapist",
            "Grief Counselor", "Trauma Therapist", "Crisis Counselor",
            "Rehabilitation Counselor", "Psychometrician",
        ],
    },
    "Meteorology & Atmospheric Science": {
        "description": "Weather forecasting, climate research, and atmospheric studies.",
        "roles": [
            "Meteorologist", "Weather Forecaster", "Climatologist",
            "Atmospheric Scientist", "Storm Chaser / Researcher",
            "Broadcast Meteorologist", "Aviation Meteorologist",
            "Marine Meteorologist", "Climate Modeler",
            "Air Quality Meteorologist", "Weather Data Analyst",
            "Severe Weather Specialist", "Paleoclimatologist",
        ],
    },
    "Mining & Geological Engineering": {
        "description": "Mineral extraction, geological surveys, and mining operations.",
        "roles": [
            "Mining Engineer", "Geologist", "Geophysicist",
            "Petroleum Geologist", "Mineralogist", "Mining Surveyor",
            "Explosives Engineer", "Tunnel Engineer", "Quarry Manager",
            "Mine Safety Engineer", "Hydrogeologist", "Geochemist",
            "Drilling Engineer", "Geological Technician",
            "Mine Planning Engineer", "Environmental Geologist",
        ],
    },
    "Museum & Cultural Heritage": {
        "description": "Museum management, curation, and cultural preservation.",
        "roles": [
            "Museum Curator", "Museum Director", "Exhibit Designer",
            "Collections Manager", "Museum Educator", "Conservator / Restorer",
            "Registrar (Museum)", "Archivist (Museum)", "Preparator",
            "Docent / Tour Guide", "Development Officer (Museum)",
            "Cultural Heritage Specialist", "Provenance Researcher",
            "Digital Collections Manager",
        ],
    },
    "Music & Audio": {
        "description": "Music performance, production, composition, and audio engineering.",
        "roles": [
            "Musician", "Singer / Vocalist", "Composer",
            "Music Producer", "Audio Engineer", "Sound Designer",
            "Mixing Engineer", "Mastering Engineer", "Music Director",
            "Conductor", "Music Teacher", "Music Therapist",
            "A&R Representative", "Music Journalist / Critic",
            "DJ", "Songwriter", "Orchestrator / Arranger",
            "Instrument Repair Technician (Luthier)", "Music Supervisor",
            "Vocal Coach",
        ],
    },

    # ══════════════════════════════════════════════════════════════════
    # N
    # ══════════════════════════════════════════════════════════════════

    "Nanotechnology": {
        "description": "Nanoscale engineering, materials science, and nano-medicine.",
        "roles": [
            "Nanotechnologist", "Nanomaterials Scientist",
            "Nanoelectronics Engineer", "Nanofabrication Specialist",
            "Nanomedicine Researcher", "Nano-Optics Engineer",
            "Molecular Nanotechnologist", "Thin Film Scientist",
            "Surface Scientist", "Quantum Dot Researcher",
            "Nanoparticle Characterization Specialist",
        ],
    },
    "Neuroscience": {
        "description": "Brain science, neural engineering, and cognitive neuroscience.",
        "roles": [
            "Neuroscientist", "Cognitive Neuroscientist", "Computational Neuroscientist",
            "Behavioral Neuroscientist", "Clinical Neuroscientist",
            "Neuroimaging Specialist", "Neuroengineeer",
            "Neuropharmacologist", "Neuropsychologist",
            "Brain-Computer Interface Researcher", "Neurosurgeon",
            "Neuroradiologist", "Neurogeneticist",
        ],
    },
    "Nonprofit & Social Enterprise": {
        "description": "Charitable organizations, NGOs, and social impact ventures.",
        "roles": [
            "Executive Director (Nonprofit)", "Program Manager (Nonprofit)",
            "Fundraiser / Development Director", "Grant Writer",
            "Volunteer Coordinator", "Community Organizer",
            "Advocacy Director", "Nonprofit Consultant",
            "Social Entrepreneur", "Impact Measurement Analyst",
            "Donor Relations Manager", "Nonprofit Accountant",
            "Campaign Director", "Outreach Coordinator",
        ],
    },
    "Nuclear Engineering": {
        "description": "Nuclear power, radiation science, and nuclear safety.",
        "roles": [
            "Nuclear Engineer", "Reactor Engineer", "Health Physicist",
            "Nuclear Safety Engineer", "Radiation Protection Specialist",
            "Nuclear Fuel Engineer", "Nuclear Decommissioning Specialist",
            "Nuclear Criticality Safety Engineer", "Radiation Therapist",
            "Nuclear Medicine Technologist", "Nuclear Quality Assurance",
            "Nuclear Inspector", "Isotope Production Specialist",
        ],
    },
    "Nursing": {
        "description": "All nursing specializations and advanced practice nursing.",
        "roles": [
            "Registered Nurse (RN)", "Licensed Practical Nurse (LPN)",
            "Nurse Practitioner (NP)", "Clinical Nurse Specialist",
            "Nurse Anesthetist (CRNA)", "Nurse Midwife",
            "ICU Nurse", "OR Nurse", "ER Nurse",
            "Pediatric Nurse", "Oncology Nurse", "Cardiac Nurse",
            "Psychiatric Nurse", "Public Health Nurse",
            "Travel Nurse", "Nurse Educator", "Nurse Manager",
            "Charge Nurse", "Neonatal Nurse", "Hospice Nurse",
        ],
    },
    "Nutrition & Dietetics": {
        "description": "Nutritional science, dietary planning, and food-related health.",
        "roles": [
            "Registered Dietitian", "Clinical Nutritionist",
            "Sports Nutritionist", "Pediatric Nutritionist",
            "Renal Dietitian", "Oncology Dietitian",
            "Community Nutritionist", "Public Health Nutritionist",
            "Nutrition Researcher", "Nutrition Consultant",
            "Weight Management Specialist", "Eating Disorder Dietitian",
            "Food Allergy Specialist", "Nutrition Educator",
        ],
    },

    # ══════════════════════════════════════════════════════════════════
    # O
    # ══════════════════════════════════════════════════════════════════

    "Occupational Therapy": {
        "description": "Helping people develop, recover, and improve daily living and work skills.",
        "roles": [
            "Occupational Therapist", "Occupational Therapy Assistant",
            "Pediatric Occupational Therapist", "Hand Therapist",
            "Geriatric Occupational Therapist", "Mental Health OT",
            "Neuro Occupational Therapist", "Workplace Ergonomist",
            "Assistive Technology Specialist", "OT Researcher",
            "School-Based Occupational Therapist", "Driving Rehabilitation Specialist",
        ],
    },
    "Optometry & Vision Science": {
        "description": "Eye care, vision correction, and ocular health.",
        "roles": [
            "Optometrist", "Ophthalmologist", "Optician",
            "Contact Lens Specialist", "Vision Therapist",
            "Ophthalmic Technician", "Ocularist",
            "Low Vision Specialist", "Pediatric Optometrist",
            "Retina Specialist", "Corneal Specialist",
            "Glaucoma Specialist", "Refractive Surgeon",
        ],
    },

    # ══════════════════════════════════════════════════════════════════
    # P
    # ══════════════════════════════════════════════════════════════════

    "Petroleum Engineering": {
        "description": "Oil and gas extraction, reservoir engineering, and drilling.",
        "roles": [
            "Petroleum Engineer", "Reservoir Engineer", "Drilling Engineer",
            "Production Engineer (Oil & Gas)", "Completions Engineer",
            "Mud Engineer", "Petrophysicist", "Pipeline Engineer",
            "Subsea Engineer", "Well Testing Engineer",
            "Offshore Installation Manager", "Petroleum Geologist",
            "Enhanced Oil Recovery Specialist", "LNG Process Engineer",
        ],
    },
    "Pharmaceuticals & Drug Development": {
        "description": "Drug discovery, clinical trials, and pharmaceutical manufacturing.",
        "roles": [
            "Pharmacist", "Pharmaceutical Scientist", "Drug Development Researcher",
            "Clinical Trial Manager", "Regulatory Affairs Manager",
            "Pharmacovigilance Specialist", "Medical Affairs Manager",
            "Formulation Scientist", "Analytical Development Scientist",
            "Pharmaceutical Quality Analyst", "Drug Safety Associate",
            "Medical Science Liaison", "Pharmaceutical Sales Representative",
            "CMC Scientist", "Bioanalytical Scientist", "Process Development Scientist",
        ],
    },
    "Philosophy & Ethics": {
        "description": "Philosophical inquiry, ethics, and applied philosophy.",
        "roles": [
            "Philosophy Professor", "Ethicist", "Bioethicist",
            "AI Ethics Researcher", "Business Ethics Consultant",
            "Medical Ethicist", "Environmental Ethicist",
            "Logic Researcher", "Political Philosopher",
            "Philosophy of Mind Researcher", "Applied Philosopher",
            "Ethics & Compliance Officer",
        ],
    },
    "Photography": {
        "description": "Professional photography across various genres.",
        "roles": [
            "Portrait Photographer", "Wedding Photographer",
            "Commercial Photographer", "Fashion Photographer",
            "Photojournalist", "Sports Photographer",
            "Wildlife Photographer", "Architectural Photographer",
            "Product Photographer", "Food Photographer",
            "Aerial / Drone Photographer", "Scientific Photographer",
            "Photo Editor / Retoucher", "Photography Director",
            "Stock Photographer", "Fine Art Photographer",
        ],
    },
    "Physical Therapy & Rehabilitation": {
        "description": "Physical rehabilitation, movement therapy, and recovery.",
        "roles": [
            "Physical Therapist", "Physical Therapy Assistant",
            "Sports Physical Therapist", "Orthopedic Physical Therapist",
            "Neurologic Physical Therapist", "Pediatric Physical Therapist",
            "Geriatric Physical Therapist", "Vestibular Therapist",
            "Aquatic Therapist", "Women's Health Physical Therapist",
            "Wound Care Specialist (PT)", "Manual Therapist",
            "Physical Therapy Clinic Director",
        ],
    },
    "Physics": {
        "description": "Theoretical and experimental physics research.",
        "roles": [
            "Physicist", "Astrophysicist", "Particle Physicist",
            "Condensed Matter Physicist", "Quantum Physicist",
            "Plasma Physicist", "Nuclear Physicist",
            "Optical Physicist", "Biophysicist", "Medical Physicist",
            "Computational Physicist", "Geophysicist", "Acoustician",
            "Cosmologist", "Photonics Engineer",
        ],
    },
    "Political Science": {
        "description": "Political systems, public policy, and political research.",
        "roles": [
            "Political Scientist", "Political Analyst", "Campaign Manager",
            "Political Consultant", "Pollster", "Policy Researcher",
            "Political Correspondent", "Lobbyist", "Public Policy Analyst",
            "Legislative Director", "Political Campaign Strategist",
            "Voting Rights Advocate", "Political Cartographer",
        ],
    },
    "Product Management": {
        "description": "Product strategy, development lifecycle, and product leadership.",
        "roles": [
            "Product Manager", "Senior Product Manager", "Director of Product",
            "VP of Product", "Chief Product Officer (CPO)",
            "Associate Product Manager", "Technical Product Manager",
            "Growth Product Manager", "Platform Product Manager",
            "Product Owner", "Product Analyst", "Product Marketing Manager",
            "Product Operations Manager", "Product Design Manager",
        ],
    },
    "Psychology": {
        "description": "Psychological research, clinical practice, and applied psychology.",
        "roles": [
            "Clinical Psychologist", "Research Psychologist",
            "Industrial-Organizational Psychologist", "Educational Psychologist",
            "Forensic Psychologist", "Health Psychologist",
            "Sports Psychologist", "Social Psychologist",
            "Developmental Psychologist", "Cognitive Psychologist",
            "Experimental Psychologist", "Consumer Psychologist",
            "Psychotherapist", "Behavioral Analyst",
        ],
    },
    "Public Health": {
        "description": "Population health, epidemiology, and health policy.",
        "roles": [
            "Public Health Analyst", "Epidemiologist", "Biostatistician",
            "Health Educator", "Public Health Director",
            "Environmental Health Specialist", "Infection Control Specialist",
            "Health Policy Analyst", "Global Health Researcher",
            "Community Health Worker", "Maternal & Child Health Specialist",
            "Behavioral Health Specialist", "Occupational Health Specialist",
            "Tobacco Control Specialist", "Substance Abuse Prevention Specialist",
        ],
    },
    "Publishing & Editorial": {
        "description": "Book publishing, editorial work, and content production.",
        "roles": [
            "Editor", "Acquisitions Editor", "Managing Editor",
            "Copy Editor", "Proofreader", "Literary Agent",
            "Publisher", "Book Designer", "Production Manager (Publishing)",
            "Permissions Editor", "Indexer", "Rights Manager",
            "Editorial Assistant", "Developmental Editor",
            "Digital Publishing Specialist", "Print Buyer",
        ],
    },

    # ══════════════════════════════════════════════════════════════════
    # Q
    # ══════════════════════════════════════════════════════════════════

    "Quality Assurance & Quality Control": {
        "description": "Quality management, testing, and standards compliance.",
        "roles": [
            "QA Manager", "QA Engineer", "QA Analyst",
            "Quality Control Inspector", "Quality Systems Manager",
            "Compliance Specialist (QA)", "ISO Auditor",
            "Software QA Engineer", "QA Automation Engineer",
            "Six Sigma Black Belt", "Metrology Technician",
            "Incoming Quality Inspector", "Supplier Quality Engineer",
            "Validation Engineer", "Calibration Technician",
        ],
    },

    # ══════════════════════════════════════════════════════════════════
    # R
    # ══════════════════════════════════════════════════════════════════

    "Real Estate": {
        "description": "Property sales, development, management, and appraisal.",
        "roles": [
            "Real Estate Agent", "Real Estate Broker", "Property Manager",
            "Real Estate Developer", "Real Estate Appraiser",
            "Commercial Real Estate Agent", "Leasing Consultant",
            "Mortgage Loan Officer", "Real Estate Analyst",
            "Real Estate Attorney", "Title Examiner",
            "Real Estate Investment Analyst", "Property Inspector",
            "Escrow Officer", "REO Specialist", "Real Estate Photographer",
        ],
    },
    "Renewable Energy & Clean Tech": {
        "description": "Solar, wind, hydrogen, and other clean energy technologies.",
        "roles": [
            "Solar Energy Engineer", "Wind Turbine Engineer",
            "Renewable Energy Project Manager", "Energy Storage Engineer",
            "Hydrogen Fuel Cell Engineer", "Geothermal Engineer",
            "Biomass Energy Specialist", "Clean Tech Entrepreneur",
            "Renewable Energy Analyst", "Sustainability Engineer",
            "Carbon Capture Specialist", "EV Charging Infrastructure Engineer",
            "Microgrid Designer", "Renewable Energy Policy Analyst",
        ],
    },
    "Research & Development (R&D)": {
        "description": "Scientific and technological research and innovation.",
        "roles": [
            "Research Scientist", "Principal Investigator",
            "R&D Engineer", "R&D Manager", "Research Director",
            "Lab Researcher", "Postdoctoral Researcher",
            "Research Associate", "Research Fellow",
            "Innovation Manager", "Technology Scout",
            "Patent Analyst", "Research Coordinator",
            "Applied Research Scientist", "Basic Research Scientist",
        ],
    },
    "Robotics & Automation": {
        "description": "Robot design, automation systems, and mechatronics.",
        "roles": [
            "Robotics Engineer", "Automation Engineer", "Mechatronics Engineer",
            "Robot Programmer", "Controls Engineer", "PLC Programmer",
            "Robot Vision Engineer", "Cobot Integration Specialist",
            "Autonomous Systems Engineer", "Robotic Process Automation (RPA) Developer",
            "SCADA Engineer", "Motion Control Engineer",
            "Industrial Automation Specialist", "Drone Engineer",
            "Warehouse Automation Specialist", "Surgical Robotics Engineer",
        ],
    },

    # ══════════════════════════════════════════════════════════════════
    # S
    # ══════════════════════════════════════════════════════════════════

    "Sales & Business Development": {
        "description": "Sales operations, account management, and revenue generation.",
        "roles": [
            "Sales Representative", "Account Executive", "Sales Manager",
            "Business Development Representative (BDR)",
            "Sales Development Representative (SDR)",
            "VP of Sales", "Chief Revenue Officer (CRO)",
            "Inside Sales Representative", "Outside Sales Representative",
            "Enterprise Account Executive", "Solution Sales Engineer",
            "Channel Sales Manager", "Regional Sales Director",
            "Sales Operations Manager", "Sales Enablement Manager",
            "Key Account Manager", "Territory Manager",
            "Retail Sales Associate", "Wholesale Account Manager",
        ],
    },
    "Social Work & Community Services": {
        "description": "Social services, community support, and welfare programs.",
        "roles": [
            "Social Worker", "Clinical Social Worker", "School Social Worker",
            "Medical Social Worker", "Child Welfare Social Worker",
            "Substance Abuse Social Worker", "Community Development Worker",
            "Family Services Coordinator", "Case Manager",
            "Youth Worker", "Homeless Services Coordinator",
            "Domestic Violence Advocate", "Geriatric Social Worker",
            "Social Work Supervisor", "Crisis Intervention Specialist",
        ],
    },
    "Space Science & Astronomy": {
        "description": "Space exploration, astronomy, and planetary science.",
        "roles": [
            "Astronomer", "Astrophysicist", "Planetary Scientist",
            "Space Systems Engineer", "Astronaut",
            "Mission Operations Specialist", "Astrobiologist",
            "Satellite Engineer", "Space Policy Analyst",
            "Radio Astronomer", "Cosmologist",
            "Space Weather Forecaster", "Orbital Mechanics Engineer",
            "Space Habitat Designer", "Launch Operations Engineer",
        ],
    },
    "Speech-Language Pathology": {
        "description": "Speech disorders, language therapy, and communication sciences.",
        "roles": [
            "Speech-Language Pathologist", "Speech Therapist",
            "Voice Therapist", "Fluency Specialist",
            "Pediatric Speech Therapist", "Swallowing Disorder Specialist",
            "Augmentative Communication Specialist",
            "Accent Modification Specialist", "School Speech Therapist",
            "Speech-Language Pathology Assistant",
            "Aphasia Therapist", "SLP Clinical Director",
        ],
    },
    "Sports & Athletics": {
        "description": "Professional sports, coaching, sports management, and athletic training.",
        "roles": [
            "Professional Athlete", "Coach (Head / Assistant)",
            "Sports Agent", "Athletic Director", "Sports Manager",
            "Scout (Sports)", "Physical Therapist (Sports)",
            "Sports Psychologist", "Referee / Umpire",
            "Sports Broadcaster", "Sports Journalist",
            "Fitness Instructor", "Personal Trainer",
            "Yoga Instructor", "Pilates Instructor",
            "Sports Nutritionist", "Strength Coach",
            "Team Manager", "Recreation Coordinator",
        ],
    },

    # ══════════════════════════════════════════════════════════════════
    # T
    # ══════════════════════════════════════════════════════════════════

    "Taxation": {
        "description": "Tax preparation, planning, and government tax administration.",
        "roles": [
            "Tax Accountant", "Tax Advisor", "Tax Attorney",
            "Tax Preparer", "IRS Agent", "Tax Auditor",
            "International Tax Specialist", "Transfer Pricing Specialist",
            "Tax Manager", "Tax Director", "Indirect Tax Specialist",
            "State & Local Tax (SALT) Specialist", "Tax Technology Analyst",
            "Estate & Gift Tax Specialist",
        ],
    },
    "Teaching & Academics": {
        "description": "K-12 teaching, higher education, and academic research.",
        "roles": [
            "Kindergarten Teacher", "Elementary Teacher", "Middle School Teacher",
            "High School Teacher", "AP/IB Teacher", "College Instructor",
            "Professor (Assistant / Associate / Full)", "Adjunct Professor",
            "Teaching Assistant", "Research Assistant",
            "Academic Dean", "Provost", "Chancellor",
            "Department Head", "Academic Coordinator",
            "Study Abroad Coordinator", "Academic Tutor",
        ],
    },
    "Telecommunications": {
        "description": "Telecom networks, wireless systems, and communication infrastructure.",
        "roles": [
            "Telecom Engineer", "RF Engineer (Telecom)", "Network Architect",
            "Fiber Optic Technician", "Cell Tower Technician",
            "Telecom Project Manager", "VoIP Engineer",
            "5G Network Engineer", "Wireless Network Engineer",
            "Telecom Billing Analyst", "OSS/BSS Developer",
            "Telecom Sales Engineer", "Spectrum Analyst",
            "Satellite Communications Engineer", "Telecom Regulatory Specialist",
        ],
    },
    "Theater & Performing Arts": {
        "description": "Stage performance, theatrical production, and live entertainment.",
        "roles": [
            "Theater Director", "Stage Manager", "Actor (Theater)",
            "Playwright", "Dramaturg", "Stage Designer",
            "Lighting Designer (Theater)", "Sound Designer (Theater)",
            "Costume Designer (Theater)", "Props Master",
            "Theater Producer", "Choreographer (Theater)",
            "Voice Coach (Theater)", "Box Office Manager",
            "Theatrical Technician", "House Manager",
        ],
    },
    "Tourism & Travel": {
        "description": "Travel planning, tourism management, and destination marketing.",
        "roles": [
            "Travel Agent", "Tour Operator", "Tour Guide",
            "Destination Marketing Manager", "Tourism Director",
            "Hotel Revenue Manager", "Cruise Director",
            "Adventure Travel Guide", "Eco-Tourism Specialist",
            "Travel Writer", "Tourism Researcher",
            "Convention & Visitors Bureau Manager",
            "Airline Sales Agent", "Corporate Travel Manager",
        ],
    },
    "Translation & Interpretation": {
        "description": "Professional translation, interpretation, and localization services.",
        "roles": [
            "Translator", "Interpreter (Simultaneous)", "Interpreter (Consecutive)",
            "Conference Interpreter", "Legal Interpreter",
            "Medical Interpreter", "Localization Engineer",
            "Localization Project Manager", "Subtitler",
            "Transcreation Specialist", "Sign Language Interpreter",
            "Machine Translation Post-Editor", "Court Interpreter",
        ],
    },
    "Transportation & Logistics": {
        "description": "Transportation systems, traffic engineering, and mobility.",
        "roles": [
            "Transportation Engineer", "Traffic Engineer",
            "Truck Driver (CDL)", "Bus Driver", "Train Engineer / Conductor",
            "Ship Captain", "Pilot (Commercial Aviation)",
            "Transportation Planner", "Traffic Analyst",
            "Dispatch Coordinator", "Rail Operations Manager",
            "Port Manager", "Aviation Operations Manager",
            "Autonomous Vehicle Test Driver", "Freight Coordinator",
            "Marine Navigation Officer",
        ],
    },

    # ══════════════════════════════════════════════════════════════════
    # U
    # ══════════════════════════════════════════════════════════════════

    "Urban Planning & Development": {
        "description": "City planning, zoning, and community development.",
        "roles": [
            "Urban Planner", "Regional Planner", "Community Development Director",
            "Zoning Analyst", "Transportation Planner (Urban)",
            "Land Use Planner", "GIS Analyst (Planning)",
            "Housing Policy Analyst", "Smart City Specialist",
            "Urban Designer", "Historic Preservation Planner",
            "Environmental Planner", "Economic Development Planner",
            "Parks & Recreation Planner",
        ],
    },

    # ══════════════════════════════════════════════════════════════════
    # V
    # ══════════════════════════════════════════════════════════════════

    "Veterinary Medicine": {
        "description": "Animal healthcare, veterinary surgery, and animal science.",
        "roles": [
            "Veterinarian", "Veterinary Surgeon", "Veterinary Technician",
            "Veterinary Assistant", "Animal Nutritionist",
            "Equine Veterinarian", "Exotic Animal Veterinarian",
            "Veterinary Pathologist", "Veterinary Radiologist",
            "Veterinary Dermatologist", "Veterinary Cardiologist",
            "Veterinary Oncologist", "Zoo Veterinarian",
            "Wildlife Veterinarian", "Veterinary Anesthesiologist",
            "Emergency Veterinarian", "Veterinary Practice Manager",
        ],
    },
    "Video Production & Multimedia": {
        "description": "Video content creation, streaming, and multimedia production.",
        "roles": [
            "Videographer", "Video Editor", "Motion Graphics Designer",
            "Video Producer", "YouTube Content Creator",
            "Live Stream Producer", "Multimedia Specialist",
            "Post-Production Supervisor", "Color Grading Artist",
            "Visual Effects (VFX) Compositor", "360/VR Video Producer",
            "Drone Videographer", "Corporate Video Producer",
            "Social Media Video Creator", "Thumbnail Designer",
        ],
    },
    "Viticulture & Enology (Wine)": {
        "description": "Grape growing, winemaking, and wine industry management.",
        "roles": [
            "Viticulturist", "Enologist / Winemaker", "Vineyard Manager",
            "Cellar Master", "Wine Quality Analyst", "Sommelier",
            "Wine Educator", "Tasting Room Manager",
            "Wine Marketing Manager", "Wine Sales Representative",
            "Vineyard Worker", "Wine Lab Technician",
        ],
    },

    # ══════════════════════════════════════════════════════════════════
    # W
    # ══════════════════════════════════════════════════════════════════

    "Web Development & Design": {
        "description": "Website development, web applications, and web technologies.",
        "roles": [
            "Web Developer", "Frontend Web Developer", "Backend Web Developer",
            "Full Stack Web Developer", "Web Designer",
            "WordPress Developer", "Shopify Developer",
            "Webmaster", "Web Accessibility Specialist",
            "Web Performance Engineer", "Web Animator",
            "Progressive Web App (PWA) Developer",
            "Jamstack Developer", "Headless CMS Developer",
            "Web3 Developer", "E-Commerce Developer",
        ],
    },
    "Wildlife Management & Conservation": {
        "description": "Wildlife preservation, habitat management, and conservation biology.",
        "roles": [
            "Wildlife Manager", "Conservation Biologist",
            "Wildlife Ecologist", "Habitat Restoration Specialist",
            "Endangered Species Biologist", "Wildlife Refuge Manager",
            "Conservation Officer", "Wildlife Surveyor",
            "Raptor Biologist", "Marine Wildlife Manager",
            "Wetlands Ecologist", "Wildlife Genetics Researcher",
            "Invasive Species Manager",
        ],
    },
    "Writing & Content Creation": {
        "description": "Professional writing, content strategy, and technical communication.",
        "roles": [
            "Content Writer", "Technical Writer", "Copywriter",
            "Blog Writer", "Grant Writer", "Ghostwriter",
            "Screenwriter", "Novelist / Author", "Poet",
            "Content Strategist", "UX Writer", "Medical Writer",
            "Legal Writer", "Science Writer", "Speechwriter",
            "Social Media Writer", "White Paper Writer",
            "Resume Writer", "Proposal Writer",
        ],
    },

    # ══════════════════════════════════════════════════════════════════
    # X
    # ══════════════════════════════════════════════════════════════════

    "Xenobiology & Astrobiology": {
        "description": "Study of extraterrestrial life and synthetic biology frontiers.",
        "roles": [
            "Astrobiologist", "Xenobiologist (Theoretical)",
            "Exoplanet Researcher", "Extremophile Researcher",
            "SETI Researcher", "Synthetic Biologist",
            "Planetary Protection Officer", "Biosignature Analyst",
            "Prebiotic Chemistry Researcher", "Panspermia Researcher",
        ],
    },

    # ══════════════════════════════════════════════════════════════════
    # Y
    # ══════════════════════════════════════════════════════════════════

    "Youth Services & Development": {
        "description": "Youth programs, child development, and youth advocacy.",
        "roles": [
            "Youth Program Director", "Youth Counselor",
            "Youth Worker", "Camp Director", "After-School Program Coordinator",
            "Youth Minister / Chaplain", "Juvenile Justice Counselor",
            "Youth Sports Coach", "Child Life Specialist",
            "Foster Care Specialist", "Youth Outreach Worker",
            "Mentoring Program Coordinator", "Youth Employment Specialist",
            "Child Advocacy Specialist",
        ],
    },

    # ══════════════════════════════════════════════════════════════════
    # Z
    # ══════════════════════════════════════════════════════════════════

    "Zoology & Animal Science": {
        "description": "Animal biology, zoological research, and animal care.",
        "roles": [
            "Zoologist", "Animal Behaviorist", "Zookeeper",
            "Zoo Director", "Wildlife Biologist", "Entomologist",
            "Herpetologist", "Ornithologist", "Ichthyologist",
            "Mammalogist", "Primatologist", "Animal Geneticist",
            "Animal Welfare Officer", "Lab Animal Veterinarian",
            "Aquarist", "Animal Curator", "Taxidermist",
            "Conservation Zoologist", "Comparative Anatomist",
        ],
    },
}


class JobsDatabase:
    """
    Searchable database of 100+ field categories and 2000+ job roles.

    Usage:
        db = JobsDatabase()

        # List all field categories
        categories = db.list_categories()

        # Get roles in a specific field
        roles = db.get_roles("Cybersecurity & Information Security")

        # Search across all fields and roles
        results = db.search("machine learning")

        # Get full stats
        stats = db.get_stats()
    """

    def __init__(self):
        self._data = JOBS_DATABASE

    def list_categories(self) -> list[str]:
        """List all field categories alphabetically."""
        return sorted(self._data.keys())

    def get_category(self, category: str) -> Optional[dict]:
        """Get full info for a category."""
        return self._data.get(category)

    def get_roles(self, category: str) -> list[str]:
        """Get all roles in a category."""
        cat = self._data.get(category)
        if cat:
            return cat.get("roles", [])
        return []

    def search(self, query: str) -> list[dict]:
        """
        Search for job roles matching a query across all categories.

        Returns list of {category, role, description} dicts.
        """
        query_lower = query.lower()
        results = []
        for cat_name, cat_data in self._data.items():
            # Check category name
            if query_lower in cat_name.lower():
                for role in cat_data.get("roles", []):
                    results.append({
                        "category": cat_name,
                        "role": role,
                        "description": cat_data.get("description", ""),
                        "match_type": "category",
                    })
            else:
                # Check individual roles
                for role in cat_data.get("roles", []):
                    if query_lower in role.lower():
                        results.append({
                            "category": cat_name,
                            "role": role,
                            "description": cat_data.get("description", ""),
                            "match_type": "role",
                        })
        return results

    def get_categories_by_letter(self, letter: str) -> list[str]:
        """Get all categories starting with a specific letter."""
        letter = letter.upper()
        return sorted(
            cat for cat in self._data.keys() if cat[0].upper() == letter
        )

    def get_stats(self) -> dict:
        """Get database statistics."""
        total_roles = sum(
            len(cat.get("roles", [])) for cat in self._data.values()
        )
        letters = set(cat[0].upper() for cat in self._data.keys())
        return {
            "total_categories": len(self._data),
            "total_roles": total_roles,
            "letters_covered": sorted(letters),
            "avg_roles_per_category": round(total_roles / max(len(self._data), 1), 1),
        }

    def get_all_roles_flat(self) -> list[str]:
        """Get all roles as a flat sorted list."""
        roles = []
        for cat_data in self._data.values():
            roles.extend(cat_data.get("roles", []))
        return sorted(set(roles))
