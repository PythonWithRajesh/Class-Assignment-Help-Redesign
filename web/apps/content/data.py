"""Structured content definitions for the redesigned public homepage."""

NAV_LINKS = [
    {"label": "Home", "href": "#home", "key": "home"},
    {"label": "Services", "href": "#services", "key": "services"},
    {"label": "Trust & Proof", "href": "#trust", "key": "trust"},
    {"label": "Process", "href": "#process", "key": "process"},
    {"label": "Pricing", "href": "#pricing", "key": "pricing"},
    {"label": "FAQs", "href": "#faqs", "key": "faqs"},
]

HERO_CONTENT = {
    "eyebrow": "Academic Excellence • Dedicated Subject Specialists",
    "headline": "Structured Academic Support Built for Rigorous Coursework.",
    "subheadline": (
        "Partner with verified graduate and doctoral specialists for custom "
        "research guidance, problem-set walkthroughs, technical editing, and "
        "deadline-ready academic drafts tailored to your syllabus."
    ),
    "primary_cta": {"label": "Request Assignment Help", "href": "#contact"},
    "secondary_cta": {"label": "Estimate Your Quote", "href": "#pricing"},
    "trust_strip": [
        "100% Original, Cited Work",
        "Rubric-Aligned Formatting",
        "Confidential Student Portal",
        "On-Time Delivery Guarantee",
    ],
    "brief_card": {
        "badge": "Live Quality Standard",
        "title": "Academic Rubric & Originality Check",
        "rows": [
            {"label": "Citation Frameworks", "value": "APA 7th, MLA 9th, Chicago, IEEE, Harvard"},
            {"label": "Originality Screening", "value": "Similarity check + full reference audit"},
            {"label": "Revision Window", "value": "Complimentary rubric-aligned revisions"},
            {"label": "Turnaround Options", "value": "Flexible 24h urgent to 14-day deep research"},
        ],
    },
}

SERVICE_CATEGORIES = [
    {"key": "all", "label": "All Disciplines"},
    {"key": "writing", "label": "Writing & Research"},
    {"key": "stem", "label": "STEM & Quantitative"},
    {"key": "editing", "label": "Editing & Capstone"},
]

SERVICE_HIGHLIGHTS = [
    {
        "icon": "essay",
        "category": "writing",
        "service_code": "writing",
        "turnaround": "From 24h",
        "title": "Essays & Research Papers",
        "description": (
            "Thesis-driven analytical essays, literature reviews, and peer-reviewed "
            "source synthesis formatted strictly to your department style guide."
        ),
        "tags": ["APA / MLA / Chicago", "Peer-Reviewed Sources"],
    },
    {
        "icon": "stem",
        "category": "stem",
        "service_code": "stem",
        "turnaround": "From 24h",
        "title": "STEM & Coding Assignments",
        "description": (
            "Step-by-step solutions and well-documented code across mathematics, "
            "statistics, physics, engineering, and computer science coursework."
        ),
        "tags": ["Python / R / MATLAB", "Step-by-Step Proofs"],
    },
    {
        "icon": "case",
        "category": "writing",
        "service_code": "case",
        "turnaround": "From 48h",
        "title": "Case Studies & Business Reports",
        "description": (
            "Applied strategic frameworks, financial modeling, and executive "
            "summaries grounded in real industry and empirical datasets."
        ),
        "tags": ["SWOT / Financial Models", "Executive Briefs"],
    },
    {
        "icon": "thesis",
        "category": "editing",
        "service_code": "thesis",
        "turnaround": "Milestone-Based",
        "title": "Dissertation & Thesis Support",
        "description": (
            "Structured methodology design, chapter-by-chapter drafting support, "
            "and statistical analysis guidance for undergraduate and graduate capstones."
        ),
        "tags": ["Proposal & Lit Review", "SPSS / Stata / R"],
    },
    {
        "icon": "editing",
        "category": "editing",
        "service_code": "editing",
        "turnaround": "From 12h",
        "title": "Proofreading & Academic Editing",
        "description": (
            "Line-by-line scholarly clarity improvements, argument flow checks, "
            "and meticulous reference list verification before submission."
        ),
        "tags": ["Tone & Clarity", "Citation Verification"],
    },
    {
        "icon": "lab",
        "category": "stem",
        "service_code": "lab",
        "turnaround": "From 24h",
        "title": "Lab Reports & Data Analysis",
        "description": (
            "Clear experimental methodology documentation, reproducible charts, "
            "and error-analysis discussions built from your lab observations."
        ),
        "tags": ["LaTeX / Charts", "Reproducible Methods"],
    },
]

TRUST_METRICS = [
    {"value": "450+", "label": "Vetted Subject Specialists", "detail": "Master's & PhD-qualified mentors across 60+ disciplines"},
    {"value": "99.2%", "label": "On-Time Delivery Rate", "detail": "Milestone tracking built around strict submission windows"},
    {"value": "100%", "label": "Originality Verified", "detail": "Every draft written from scratch with verified citations"},
    {"value": "4.9 / 5", "label": "Student Satisfaction", "detail": "Rated for clarity, rubric alignment, and responsive support"},
]

TRUST_PILLARS = [
    {
        "title": "Subject-Matched Academic Specialists",
        "description": (
            "Your brief is assigned exclusively to a specialist with verified "
            "coursework and research experience in your exact field."
        ),
    },
    {
        "title": "Verifiable Citations & Integrity Checks",
        "description": (
            "Every reference is traced to credible scholarly databases, formatted "
            "accurately, and screened for originality prior to delivery."
        ),
    },
    {
        "title": "Private, Encrypted & Confidential",
        "description": (
            "Your academic files, rubrics, and correspondence remain strictly "
            "confidential and are never shared or republished."
        ),
    },
]

TRUST_STANDARDS = [
    "APA 7th Edition",
    "MLA 9th Edition",
    "Chicago 17th",
    "IEEE & ACM",
    "Harvard Referencing",
    "LaTeX & Overleaf",
    "Python / R / MATLAB",
    "SPSS & Stata",
]

TESTIMONIALS = [
    {
        "quote": (
            "The methodology walkthrough and R code annotations turned a confusing "
            "econometrics problem set into something I could actually defend in seminar."
        ),
        "author": "M. Patel",
        "context": "MSc Economics • Quantitative Methods",
    },
    {
        "quote": (
            "Delivered six hours ahead of my deadline with spotless APA 7th citations "
            "and a clear outline that followed every item on our grading rubric."
        ),
        "author": "S. Alvarez",
        "context": "BSc Nursing • Evidence-Based Practice",
    },
    {
        "quote": (
            "Their structural editing tightened my literature review without losing "
            "my voice. The feedback notes were worth just as much as the edit."
        ),
        "author": "D. Brooks",
        "context": "MA History • Capstone Thesis",
    },
]

PROCESS_STEPS = [
    {
        "step": "01",
        "sla": "~2 min intake",
        "title": "Share Your Brief & Rubric",
        "description": (
            "Upload your prompt, grading rubric, word count or code requirements, "
            "and target deadline in under two minutes."
        ),
    },
    {
        "step": "02",
        "sla": "<30 min match",
        "title": "Match with a Subject Specialist",
        "description": (
            "Receive a transparent quote and get paired with a vetted specialist "
            "experienced in your course level and citation format."
        ),
    },
    {
        "step": "03",
        "sla": "Milestone QA",
        "title": "Draft, Review & Quality Check",
        "description": (
            "Track milestone progress while our editorial team verifies rubric "
            "coverage, academic sources, and originality standards."
        ),
    },
    {
        "step": "04",
        "sla": "14-day revisions",
        "title": "Receive & Request Revisions",
        "description": (
            "Download your completed package with reference notes and request "
            "complimentary rubric-aligned refinements whenever needed."
        ),
    },
]

PRICING_CTA = {
    "eyebrow": "Transparent Academic Pricing",
    "headline": "Clear Quotes Matched to Complexity, Word Count & Deadline.",
    "description": (
        "No surprise add-ons. Every quote includes source verification, "
        "formatting in your required citation style, an originality summary, "
        "and complimentary rubric-based revisions."
    ),
    "highlights": [
        {"label": "Written Coursework", "price": "From $14 / page", "note": "Includes citations & title/reference pages"},
        {"label": "STEM & Coding Tasks", "price": "From $20 / unit", "note": "Scoped by rubric complexity & language"},
        {"label": "Editing & Proofreading", "price": "From $8 / page", "note": "Clarity, structure & citation audit"},
    ],
    "estimator": {
        "levels": [
            {"value": "undergraduate", "label": "Undergraduate", "multiplier": "1.0"},
            {"value": "masters", "label": "Master's / Graduate", "multiplier": "1.25"},
            {"value": "doctoral", "label": "Doctoral / PhD", "multiplier": "1.5"},
        ],
        "services": [
            {"value": "writing", "label": "Essays & Research", "rate": 14},
            {"value": "stem", "label": "STEM & Coding", "rate": 20},
            {"value": "case", "label": "Case Studies & Business", "rate": 16},
            {"value": "thesis", "label": "Thesis / Dissertation", "rate": 19},
            {"value": "editing", "label": "Editing & Proofreading", "rate": 8},
            {"value": "lab", "label": "Lab Reports & Data", "rate": 17},
        ],
        "turnarounds": [
            {"value": "7+ days", "label": "7+ Days (Standard)", "multiplier": "1.0"},
            {"value": "3-5 days", "label": "3–5 Days", "multiplier": "1.15"},
            {"value": "48 hours", "label": "48 Hours", "multiplier": "1.35"},
            {"value": "24 hours", "label": "24 Hours (Expedited)", "multiplier": "1.6"},
        ],
    },
    "primary_cta": {"label": "Get a Custom Quote", "href": "#contact"},
    "secondary_cta": {"label": "Read Pricing FAQs", "href": "#faqs"},
}

FAQ_CATEGORIES = [
    {"key": "all", "label": "All Questions"},
    {"key": "integrity", "label": "Integrity & Subjects"},
    {"key": "deadlines", "label": "Deadlines & Revisions"},
    {"key": "pricing", "label": "Pricing & Privacy"},
]

FAQS = [
    {
        "category": "integrity",
        "question": "How do you guarantee work is original and properly cited?",
        "answer": (
            "Every assignment is drafted from scratch based on your rubric and course "
            "readings. Our quality team verifies all scholarly references and runs an "
            "originality screening check before delivery."
        ),
    },
    {
        "category": "integrity",
        "question": "Which academic levels and subjects do you cover?",
        "answer": (
            "We support undergraduate, master's, and doctoral coursework across "
            "humanities, social sciences, business, nursing, engineering, data "
            "science, mathematics, and computer science."
        ),
    },
    {
        "category": "deadlines",
        "question": "How fast can you handle urgent assignment deadlines?",
        "answer": (
            "Standard turnaround windows range from 3 to 14 days, while shorter "
            "essays, problem sets, and proofreading tasks can be accommodated on "
            "24-to-48-hour expedited schedules depending on scope."
        ),
    },
    {
        "category": "deadlines",
        "question": "What happens if my rubric changes or I need edits?",
        "answer": (
            "You can request complimentary revisions aligned with your original "
            "assignment instructions within our 14-day revision window so the final "
            "draft meets every rubric criterion."
        ),
    },
    {
        "category": "pricing",
        "question": "Are my uploaded syllabus files and identity kept confidential?",
        "answer": (
            "Yes. All brief attachments, institutional details, and communication "
            "stay strictly private and are never shared with third parties or stored "
            "in public repositories."
        ),
    },
    {
        "category": "pricing",
        "question": "How is pricing calculated before I commit?",
        "answer": (
            "Quotes are calculated upfront from three factors: academic level, "
            "scope or page/problem volume, and deadline window. You review the exact "
            "price before any work begins."
        ),
    },
]

CONTACT_CTA = {
    "eyebrow": "Ready to Get Started?",
    "headline": "Send Your Assignment Brief for a Fast, Obligation-Free Quote.",
    "description": (
        "Share your subject, deadline, and academic level. Our academic support "
        "desk reviews briefs promptly and connects you with the right specialist."
    ),
    "channels": [
        {"label": "Academic Support Desk", "value": "support@classassignmenthelp.com"},
        {"label": "Response Window", "value": "Under 30 minutes (24/7 intake)"},
        {"label": "Supported Formats", "value": "DOCX, PDF, LaTeX, Python, R, Excel"},
    ],
}


def get_homepage_context() -> dict:
    """Return structured context data for the public homepage."""
    return {
        "page_title": "Class Assignment Help | Academic Support & Assignment Guidance",
        "meta_description": (
            "Professional, rubric-aligned academic assignment help, STEM problem-set "
            "guidance, research editing, and transparent student pricing."
        ),
        "active_nav": "home",
        "nav_links": NAV_LINKS,
        "hero": HERO_CONTENT,
        "service_categories": SERVICE_CATEGORIES,
        "services": SERVICE_HIGHLIGHTS,
        "trust_metrics": TRUST_METRICS,
        "trust_pillars": TRUST_PILLARS,
        "trust_standards": TRUST_STANDARDS,
        "testimonials": TESTIMONIALS,
        "process_steps": PROCESS_STEPS,
        "pricing": PRICING_CTA,
        "faq_categories": FAQ_CATEGORIES,
        "faqs": FAQS,
        "contact": CONTACT_CTA,
    }
