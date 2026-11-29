#!/usr/bin/env python3
"""Static site generator for Jhenaidah Bar Association.

Design language: header / nav / section-title / table / card system matching the
reference bar-association layout. Content: Jhenaidah Bar Association's own
information plus clearly marked sample records where the association has not
supplied data yet.
"""
import json, os, html, shutil
from datetime import date

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = ROOT

# ----------------------------------------------------------------- settings
S = {
    "name": "Jhenaidah Bar Association",
    "name_bn": "ঝিনাইদহ জেলা আইনজীবী সমিতি",
    "established": "28 January 1883",
    "address": "Jhenaidah, Bangladesh",
    "phone": "01908309169",
    "email": "jhenidahdistrictbar@gmail.com",
    "website": "www.jhenaidahbarassociation.com",
    "hours": "10:00 AM - 4:00 PM",
    "year": "2026",
}

COUNTERS = [
    ("Total Member", "24", "user"),
    ("Male Member", "16", "user"),
    ("Female Member", "8", "user"),
    ("Committee", "15", "users"),
    ("Ex Committee", "3", "users"),
    ("Notice", "6", "book"),
]

EYEBROW = "Welcome to Jhenaidah Bar Association. Established 1883 — working for the rule of law and the interests of justice."

EXTERNAL_LINKS = [
    ("Bangladesh Bar Council", "http://www.barcouncil.gov.bd/"),
    ("Supreme Court of Bangladesh", "http://www.supremecourt.gov.bd/"),
    ("Law and Justice Division", "http://www.lawjusticediv.gov.bd/"),
    ("Laws of Bangladesh", "http://bdlaws.minlaw.gov.bd/"),
    ("Bangladesh National Portal", "https://bangladesh.gov.bd/"),
]

FORMS = [
    ("Internship Form (New)", "#"),
    ("Internship Form (Renewal)", "#"),
    ("Membership Certificate Form", "#"),
    ("Life Member Application Form", "#"),
    ("Member Number Restoration Form", "#"),
]

# ------------------------------------------------------------------- people
PEOPLE = [
    # id, name, designation, committee, photo, phone, email, blood, zilla
    ("10001", "MD. KHORSHED MIAN ALAM", "President", "executive", "p02.jpg", "01711-000101", "president@jba.org", "A+", "Jhenaidah"),
    ("10002", "MD. SHAKIBUR RAHMAN", "General Secretary", "executive", "p01.jpg", "01711-000102", "gs@jba.org", "B+", "Jhenaidah"),
    ("10003", "MD. DELWAR HOSSAIN", "Senior Vice-President", "executive", "p03.jpg", "01711-000103", "", "O+", "Jhenaidah"),
    ("10004", "MD. MIZANUR RAHMAN", "Vice-President", "executive", "p04.jpg", "01711-000104", "", "AB+", "Jhenaidah"),
    ("10005", "MD. ASHRAFUZZAMAN", "Treasurer", "executive", "p05.jpg", "01711-000105", "", "A-", "Jhenaidah"),
    ("10006", "MD. TANZILUR RAHMAN", "Senior Assistant General Secretary", "executive", "p06.jpg", "01711-000106", "", "B-", "Jhenaidah"),
    ("10007", "MD. MOSHIUR HOSSAIN", "Assistant General Secretary", "executive", "p07.jpg", "01711-000107", "", "O-", "Jhenaidah"),
    ("10008", "SABRINA SULTANA", "Library Secretary", "executive", "p08.jpg", "01711-000108", "", "A+", "Jhenaidah"),
    ("10009", "MD. RAKIBUL ISLAM", "Cultural Secretary", "executive", "p09.jpg", "01711-000109", "", "B+", "Jhenaidah"),
    ("10010", "MD. FARHAD HOSSAIN", "Office Secretary", "executive", "p01.jpg", "01711-000110", "", "O+", "Jhenaidah"),
    ("10011", "SHAHNAJ PARVIN", "Executive Member", "executive", "p08.jpg", "01711-000111", "", "AB+", "Jhenaidah"),
    ("10012", "MD. OBAIDUL HAQUE", "Executive Member", "executive", "p02.jpg", "01711-000112", "", "A-", "Jhenaidah"),
    ("10013", "MD. RAFIQUL ISLAM", "Executive Member", "executive", "p03.jpg", "01711-000113", "", "B-", "Jhenaidah"),
    ("10014", "FARZANA AKTER", "Executive Member", "executive", "p05.jpg", "01711-000114", "", "O-", "Jhenaidah"),
    ("10015", "MD. KAMRUL HASAN", "Executive Member", "executive", "p04.jpg", "01711-000115", "", "A+", "Jhenaidah"),
    ("10016", "NUSRAT JAHAN", "Member", "executive", "p06.jpg", "01711-000116", "", "B+", "Jhenaidah"),
    ("10017", "MD. ANSUR RAHMAN", "Member", "executive", "p07.jpg", "01711-000117", "", "O+", "Jhenaidah"),
    ("10018", "TANVIR AHMED", "Member", "executive", "p09.jpg", "01711-000118", "", "AB+", "Jhenaidah"),
    ("10019", "SABRINA ISLAM", "Member", "executive", "p05.jpg", "01711-000119", "", "A-", "Jhenaidah"),
    ("10020", "MD. JAHANGIR ALAM", "Member", "executive", "p02.jpg", "01711-000120", "", "B-", "Jhenaidah"),
    ("10021", "MD. MAHBUBUR RAHMAN", "Member", "executive", "p04.jpg", "01711-000121", "", "O-", "Jhenaidah"),
    ("10022", "SHARMIN SULTANA", "Member", "executive", "p06.jpg", "01711-000122", "", "A+", "Jhenaidah"),
    ("10023", "MD. NURUL AMIN", "Member", "executive", "p03.jpg", "01711-000123", "", "B+", "Jhenaidah"),
    ("10024", "MD. SHAHIDUR RAHMAN", "Member", "executive", "p07.jpg", "01711-000124", "", "O+", "Jhenaidah"),
]

EX_MEMBERS = [
    ("20001", "MD. ABDUL KARIM", "President (2022-2023)", "ex", "p04.jpg", "", "", "A+", "Jhenaidah"),
    ("20002", "MD. SHAFIQUL ISLAM", "General Secretary (2022-2023)", "ex", "p05.jpg", "", "", "B+", "Jhenaidah"),
    ("20003", "SALMA BEGUM", "Treasurer (2022-2023)", "ex", "p08.jpg", "", "", "O+", "Jhenaidah"),
]

SUB_MEMBERS = [
    ("30001", "MD. DELWAR HOSSAIN", "Convener", "sub", "p03.jpg", "", "", "O+", "Jhenaidah"),
    ("30002", "MD. MIZANUR RAHMAN", "Member Secretary", "sub", "p04.jpg", "", "", "AB+", "Jhenaidah"),
    ("30003", "MD. ASHRAFUZZAMAN", "Member", "sub", "p05.jpg", "", "", "A-", "Jhenaidah"),
    ("30004", "SABRINA SULTANA", "Member", "sub", "p08.jpg", "", "", "B-", "Jhenaidah"),
]

OFFICE_STAFF = [
    ("MD. ALAUDDIN", "Head Clerk", "01711-000201", ""),
    ("MRS. RAHIMA KHATUN", "Accountant", "01711-000202", ""),
    ("MD. JASIM UDDIN", "Computer Operator", "01711-000203", ""),
    ("MD. SUMON ALI", "Office Assistant", "01711-000204", ""),
]

NOTICES = [
    ("Annual Sports Competition 2026-2027", "2026-11-24", "Notice regarding the annual sports competition of the association."),
    ("Urgent notice regarding repayment of member loans", "2026-11-18", "All members are requested to clear their outstanding loans within the stated period."),
    ("Annual Cultural Competition 2026", "2026-11-18", "Registration for the annual cultural competition is now open."),
    ("Invitation for tender: association building construction work", "2026-11-10", "Sealed tenders are invited for the construction work of the association building."),
    ("Urgent notice regarding the orientation programme", "2026-10-30", "Newly enrolled advocates are requested to attend the orientation programme."),
    ("Circular regarding collection of membership fees", "2026-10-07", "Membership fees for the current year are being collected at the office."),
]

NEWS = [
    ("Digital services for advocates launched at the bar association", "2026-11-20", "A digital service desk has been launched to speed up member certificates and records."),
    ("Membership programme launched for new advocates", "2026-11-08", "A membership drive for newly enrolled advocates has started at the association office."),
    ("Seminar held on the use of technology in legal practice", "2026-10-22", "Senior advocates discussed case management tools and digital filing."),
    ("500 new books added to the association library", "2026-10-05", "The library collection has been expanded with new law reports and journals."),
    ("Health support programme organised for members", "2026-09-18", "A free health check-up camp was organised for members and their families."),
]

EVENTS = [
    ("Annual General Meeting 2026", "2026-12-20", "The annual general meeting of the association will be held at the association hall."),
    ("New Member Orientation Programme", "2026-12-05", "An orientation programme for newly enrolled advocates."),
    ("Annual Sports Day", "2026-11-29", "Inter-department sports competition at the district stadium."),
]

ABOUT_HTML = """
<p>The Jhenaidah Bar Association is one of the leading and renowned Bar Associations. Established on 28 January 1883 A.D., it has played an important role up to the present day in establishing the rule of law and ensuring accurate and fair judgment despite facing numerous challenges. This association has made a significant contribution to elevating Bangladesh's presence on the international stage. The Bar Association continuously advances the interests of justice in all matters.</p>
<p>Moreover, during various "Gono Andolon" (mass movements), the Jhenaidah Bar Association took to the streets, advocating for legal rights with urgency. The association's role during the "Vasa Andolon" (Language Movement) in 1952 A.D. was particularly glorious. Additionally, many distinguished members of this association actively participated in the Liberation War of 1971 A.D. as freedom fighters. The learned advocates of this association provided vital support, ensuring protection from internal and external adversaries.</p>
"""

HISTORY_HTML = """
<p>The Jhenaidah Bar Association was established on 28 January 1883 A.D. and stands among the oldest bar associations in the region. From its earliest years the association has worked to uphold the rule of law and to secure accurate and fair judgment for the people it serves.</p>
<p>During the "Vasa Andolon" of 1952 A.D. the association's role was particularly glorious. In the "Gono Andolon" (mass movements) the association took to the streets, advocating for legal rights with urgency.</p>
<p>Many distinguished members of this association actively participated in the Liberation War of 1971 A.D. as freedom fighters, and the learned advocates of the association provided vital support as counsellors and defenders.</p>
<p>Today the association continues to advance the interests of justice in all matters and to represent the advocates of Jhenaidah at national and international forums.</p>
"""

MISSION_HTML = """
<p>The Jhenaidah Bar Association exists to protect the independence of the legal profession and to secure the rule of law for every citizen.</p>
<h2>Our Mission</h2>
<ul>
  <li>To safeguard the rights and professional interests of advocates practising in Jhenaidah.</li>
  <li>To promote the rule of law and accurate, fair judgment in all courts.</li>
  <li>To maintain a well-equipped library and continuing legal education for members.</li>
  <li>To provide welfare, health and sports facilities for members and their families.</li>
</ul>
<h2>Our Vision</h2>
<p>To be a model district bar association — modern in service delivery, steadfast in professional ethics, and respected for its contribution to justice.</p>
"""

CONSTITUTION_HTML = """
<p class="muted">The constitution of the association is being prepared for online publication. For a certified copy, please contact the association office.</p>
"""

ACTIVITIES_HTML = """
<p class="muted">A record of the association's activities, programmes and social initiatives will be published here. Photographs from recent programmes are available in the gallery.</p>
"""

LIBRARY_HTML = """
<p>The association maintains a law library for its members, with law reports, journals, statutes and reference materials. Members may use the reading room during office hours.</p>
<p class="muted">Library catalogue and opening hours will be published here.</p>
"""

FINANCE_HTML = """<p>The Finance Department is a critical pillar of our organization, dedicated to managing and optimizing our financial resources to achieve stability and growth. It is responsible for developing comprehensive financial strategies, overseeing budgeting and forecasting processes, and ensuring accurate and timely financial reporting.</p>
<p>By maintaining compliance with regulatory requirements and industry standards, the department fosters accountability and transparency across all financial activities. Key functions include managing accounts payable and receivable, payroll processing, tax planning, and investment oversight to maximize returns while minimizing risks.</p>"""

CULTURAL_HTML = """<p>The Cultural Department of the association organises programmes that bring members and their families together — annual cultural competitions, observance of national days, and literary and musical evenings.</p>
<p>The department coordinates with schools and local cultural organisations of Jhenaidah to arrange events at the association hall and to encourage the children of members to take part.</p>"""

SPORTS_HTML = """<p>The Sports Department arranges the association's annual sports competition and friendly matches between members, office staff and local bar teams.</p>
<p>Events are held at the district stadium and the association premises, with prizes distributed at the annual general meeting.</p>"""

REG_CHECKLIST = """
<ol>
  <li>অনলাইনে পূরণকৃত ফরম লিগ্যাল সাইজের কাগজে প্রিন্ট করতে হবে।</li>
  <li>০৪ (চার) কপি সত্যায়িত পাসপোর্ট সাইজের রঙ্গিন ছবি (এডভোকেট ড্রেস পরিহিত)।</li>
  <li>সকল শিক্ষাগত যোগ্যতার সনদের সত্যায়িত ফটোকপি।</li>
  <li>জাতীয় পরিচয়পত্রের সত্যায়িত ফটোকপি।</li>
  <li>বাংলাদেশ বার কাউন্সিলের এনরোলমেন্ট পরীক্ষার Admit Card এর সত্যায়িত ফটোকপি।</li>
</ol>
"""


# --------------------------------------------------------- content storage
DATA_DIR = os.path.join(ROOT, "data")
DATA_FILE = os.path.join(DATA_DIR, "content.json")

PAGE_DEFAULTS = {
    "about": ("About Us", ABOUT_HTML),
    "history": ("History", HISTORY_HTML),
    "mission": ("Mission & Vision", MISSION_HTML),
    "constitution": ("Constitution", CONSTITUTION_HTML),
    "activities": ("Activities", ACTIVITIES_HTML),
    "library": ("Library", LIBRARY_HTML),
    "finance-department": ("Finance Department", FINANCE_HTML),
    "cultural-department": ("Cultural Department", CULTURAL_HTML),
    "sports-department": ("Sports Department", SPORTS_HTML),
}

GALLERY_IMAGES = [
    "slide-1.jpg", "slide-2.jpg", "slide-3.jpg", "news-1.jpg", "news-2.jpg", "news-3.jpg",
    "dept-cultural.jpg", "dept-sports.jpg", "dept-finance.jpg", "dept-library.jpg",
    "bd-shaheed-minar.jpg", "bd-memorial.jpg",
]


def default_content():
    def person(p):
        return {"id": p[0], "name": p[1], "role": p[2], "committee": p[3],
                "photo": p[4], "phone": p[5], "email": p[6], "blood": p[7], "zilla": p[8]}
    return {
        "settings": dict(S),
        "counters": [{"label": l, "value": n, "icon": i} for l, n, i in COUNTERS],
        "eyebrow": EYEBROW,
        "people": [person(p) for p in PEOPLE + EX_MEMBERS + SUB_MEMBERS],
        "office_staff": [{"name": n, "role": r, "phone": ph} for n, r, ph, _ in OFFICE_STAFF],
        "notices": [{"title": t, "date": d, "desc": x} for t, d, x in NOTICES],
        "news": [{"title": t, "date": d, "desc": x} for t, d, x in NEWS],
        "events": [{"title": t, "date": d, "desc": x} for t, d, x in EVENTS],
        "links": [{"title": t, "url": u} for t, u in EXTERNAL_LINKS],
        "forms": [{"title": t, "url": u} for t, u in FORMS],
        "pages": {k: {"title": v[0], "body": v[1]} for k, v in PAGE_DEFAULTS.items()},
        "gallery": list(GALLERY_IMAGES),
    }


def load_content():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, encoding="utf-8") as f:
                data = json.load(f)
            base = default_content()
            base.update(data)
            return base
        except Exception:
            return default_content()
    return default_content()


def apply_content():
    """Overwrite module globals so every page builder renders live data."""
    global S, COUNTERS, EYEBROW, PEOPLE, EX_MEMBERS, SUB_MEMBERS, OFFICE_STAFF
    global NOTICES, NEWS, EVENTS, EXTERNAL_LINKS, FORMS, GALLERY_IMAGES
    global ABOUT_HTML, HISTORY_HTML, MISSION_HTML, CONSTITUTION_HTML
    global ACTIVITIES_HTML, LIBRARY_HTML, FINANCE_HTML, CULTURAL_HTML, SPORTS_HTML

    c = load_content()
    S = {**S, **c.get("settings", {})}
    COUNTERS = [(x["label"], x["value"], x.get("icon", "user")) for x in c.get("counters", [])]
    EYEBROW = c.get("eyebrow", EYEBROW)

    rows = c.get("people", [])
    def tup(x):
        return (str(x.get("id", "")), x.get("name", ""), x.get("role", ""), x.get("committee", "executive"),
                x.get("photo", "p01.jpg"), x.get("phone", ""), x.get("email", ""),
                x.get("blood", ""), x.get("zilla", "Jhenaidah"))
    all_people = [tup(x) for x in rows]
    PEOPLE = [p for p in all_people if p[3] == "executive"]
    EX_MEMBERS = [p for p in all_people if p[3] == "ex"]
    SUB_MEMBERS = [p for p in all_people if p[3] == "sub"]

    OFFICE_STAFF = [(x.get("name", ""), x.get("role", ""), x.get("phone", ""), "") for x in c.get("office_staff", [])]
    NOTICES = [(x["title"], x.get("date", ""), x.get("desc", "")) for x in c.get("notices", [])]
    NEWS = [(x["title"], x.get("date", ""), x.get("desc", "")) for x in c.get("news", [])]
    EVENTS = [(x["title"], x.get("date", ""), x.get("desc", "")) for x in c.get("events", [])]
    EXTERNAL_LINKS = [(x["title"], x.get("url", "#")) for x in c.get("links", [])]
    FORMS = [(x["title"], x.get("url", "#")) for x in c.get("forms", [])]
    GALLERY_IMAGES = list(c.get("gallery", GALLERY_IMAGES))

    pages = c.get("pages", {})
    g = lambda k: pages.get(k, {}).get("body", PAGE_DEFAULTS[k][1])
    ABOUT_HTML, HISTORY_HTML, MISSION_HTML = g("about"), g("history"), g("mission")
    CONSTITUTION_HTML, ACTIVITIES_HTML, LIBRARY_HTML = g("constitution"), g("activities"), g("library")
    FINANCE_HTML = g("finance-department")
    CULTURAL_HTML = g("cultural-department")
    SPORTS_HTML = g("sports-department")


def save_defaults_file():
    os.makedirs(DATA_DIR, exist_ok=True)
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(default_content(), f, indent=1, ensure_ascii=False)


# ------------------------------------------------------------------- icons
ICONS = {
    "mail": '<svg viewBox="0 0 24 24"><path d="M2 5h20v14H2z" fill="none" stroke="currentColor" stroke-width="2"/><path d="M2 6l10 7 10-7" fill="none" stroke="currentColor" stroke-width="2"/></svg>',
    "phone": '<svg viewBox="0 0 24 24"><path d="M6 3h4l2 5-3 2a12 12 0 005 5l2-3 5 2v4a2 2 0 01-2 2A17 17 0 014 5a2 2 0 012-2z" fill="none" stroke="currentColor" stroke-width="2"/></svg>',
    "pin": '<svg viewBox="0 0 24 24"><path d="M12 22s7-7.6 7-13a7 7 0 10-14 0c0 5.4 7 13 7 13z" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="9" r="2.6" fill="none" stroke="currentColor" stroke-width="2"/></svg>',
    "clock": '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 7v5l4 2" fill="none" stroke="currentColor" stroke-width="2"/></svg>',
    "user": '<svg viewBox="0 0 24 24"><circle cx="12" cy="8" r="4" fill="none" stroke="currentColor" stroke-width="2"/><path d="M4 21c0-4 4-6 8-6s8 2 8 6" fill="none" stroke="currentColor" stroke-width="2"/></svg>',
    "users": '<svg viewBox="0 0 24 24"><circle cx="9" cy="8" r="3.4" fill="none" stroke="currentColor" stroke-width="2"/><path d="M2 20c0-3.4 3.2-5 7-5s7 1.6 7 5" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="17.5" cy="9" r="2.6" fill="none" stroke="currentColor" stroke-width="2"/></svg>',
    "book": '<svg viewBox="0 0 24 24"><path d="M4 4h7v16H4zM13 4h7v16h-7z" fill="none" stroke="currentColor" stroke-width="2"/></svg>',
    "search": '<svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="7" fill="none" stroke="currentColor" stroke-width="2"/><path d="M16.5 16.5L21 21" stroke="currentColor" stroke-width="2"/></svg>',
    "download": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M11 3h2v7.2h3.2L12 16 7.8 10.2H11z"/><path d="M4 17.5h16V21H4z"/></svg>',
    "facebook": '<svg viewBox="0 0 24 24"><path d="M13.5 22v-8h2.7l.4-3.1h-3.1V8.9c0-.9.3-1.5 1.6-1.5h1.6V4.6c-.3 0-1.3-.1-2.4-.1-2.4 0-4 1.4-4 4.1v2.3H7.6V14h2.7v8z"/></svg>',
    "youtube": '<svg viewBox="0 0 24 24"><path d="M21.6 7.2a2.6 2.6 0 00-1.8-1.8C18.2 5 12 5 12 5s-6.2 0-7.8.4A2.6 2.6 0 002.4 7.2C2 8.8 2 12 2 12s0 3.2.4 4.8a2.6 2.6 0 001.8 1.8C5.8 19 12 19 12 19s6.2 0 7.8-.4a2.6 2.6 0 001.8-1.8C22 15.2 22 12 22 12s0-3.2-.4-4.8zM10 15.5v-7l6 3.5z"/></svg>',
    "linkedin": '<svg viewBox="0 0 24 24"><path d="M4.98 3.5a2.5 2.5 0 11-.02 5 2.5 2.5 0 01.02-5zM3 9h4v12H3zM9 9h3.8v1.7h.05A4.2 4.2 0 0116.6 9c3 0 3.9 1.9 3.9 4.9V21h-4v-6.4c0-1.5 0-3.4-2.1-3.4s-2.4 1.6-2.4 3.3V21H9z"/></svg>',
    "twitter": '<svg viewBox="0 0 24 24"><path d="M22 5.9a8 8 0 01-2.3.6 4 4 0 001.8-2.2 8 8 0 01-2.5 1 4 4 0 00-6.9 3.6A11.3 11.3 0 013 4.8a4 4 0 001.2 5.3 3.9 3.9 0 01-1.8-.5 4 4 0 003.2 4 4 4 0 01-1.8.1 4 4 0 003.7 2.8A8 8 0 012 18.3 11.3 11.3 0 008.1 20c7.3 0 11.3-6.1 11.3-11.3v-.5A8 8 0 0022 5.9z"/></svg>',
    "whatsapp": '<svg viewBox="0 0 24 24"><path d="M12 2a10 10 0 00-8.6 15L2 22l5.2-1.4A10 10 0 1012 2zm0 18a8 8 0 01-4.1-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8 8 0 1112 20zm4.5-5.6c-.2-.1-1.4-.7-1.6-.8-.2-.1-.4-.1-.5.1l-.7.9c-.1.2-.3.2-.5.1a6.5 6.5 0 01-3.2-2.8c-.1-.2 0-.4.1-.5l.6-.7c.1-.2.1-.3 0-.5l-.7-1.7c-.1-.3-.3-.3-.5-.3h-.5c-.2 0-.5.1-.7.4-.3.3-.9 1-.9 2.2s.9 2.4 1 2.6c.1.2 1.7 2.8 4.2 3.8 1.9.8 2.3.7 2.7.6.5-.1 1.4-.6 1.6-1.2.2-.6.2-1.1.1-1.2z"/></svg>',
    "play": '<svg viewBox="0 0 24 24"><path d="M8 5l12 7-12 7z"/></svg>',
    "globe": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 3 2.5 15 0 18M12 3c-2.5 3-2.5 15 0 18"/></svg>',
    "send": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M2 21l20-9L2 3v7l14 2-14 2z"/></svg>',
    "person": '<svg viewBox="0 0 24 24"><circle cx="12" cy="7" r="4"/><path d="M4 21c0-4.4 3.6-7 8-7s8 2.6 8 7z"/></svg>',
    "male": '<svg viewBox="0 0 24 24"><circle cx="12" cy="6.5" r="4"/><path d="M5 21c0-4.2 3.1-7 7-7s7 2.8 7 7h-3.2l-.8 0-1-4-1 4h-2l-1-4-1 4z"/></svg>',
    "female": '<svg viewBox="0 0 24 24"><circle cx="12" cy="6.5" r="4"/><path d="M8 21c0-3 1.6-5 4-5s4 2 4 5z"/><path d="M9 15.4h6l1.6 5.6h-9.2z"/></svg>',
}


def ico(name, cls=""):
    return f'<span class="ic {cls}">{ICONS.get(name, "")}</span>'


def esc(t):
    return html.escape(str(t), quote=True)


def slug(t):
    out = "".join(c.lower() if c.isalnum() else "-" for c in t)
    while "--" in out:
        out = out.replace("--", "-")
    return out.strip("-")


NAV = [
    ("Home", "index.html", []),
    ("About", "about.html", [
        ("About Us", "about.html"),
        ("Constitution", "constitution.html"),
        ("History", "history.html"),
        ("Mission & Vision", "mission.html"),
        ("Activities", "activities.html"),
        ("Library", "library.html"),
    ]),
    ("Committee", "committee.html", [
        ("Ad Hoc Committee 2024-2025", "committee.html"),
        ("Sub Committee", "sub-committee.html"),
        ("Ex Executive Committee", "ex-cec.html"),
    ]),
    ("Member", "members.html", [
        ("Member Directory", "members.html"),
        ("Search Voter No", "voter-search.html"),
        ("Member Registration", "registration.html"),
        ("Member Login", "login.html"),
    ]),
    ("Office Staff", "office-staff.html", []),
    ("Apprentice", "apprentice.html", []),
    ("Gallery", "photo-gallery.html", [
        ("Photo Gallery", "photo-gallery.html"),
        ("Video Gallery", "video-gallery.html"),
    ]),
    ("Notice", "notice.html", []),
    ("News", "news.html", []),
    ("Events", "events.html", []),
    ("Election", "election-commission.html", [
        ("CEC Message", "cec-message.html"),
        ("Election Commission", "election-commission.html"),
        ("Ex CEC", "ex-cec-commission.html"),
        ("Voter List", "voter-list.html"),
    ]),
    ("Contact", "contact.html", []),
]


def head(title, desc="Official website of Jhenaidah Bar Association."):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Hind+Siliguri:wght@400;500;600;700&family=Open+Sans:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/site.css">
<link rel="icon" href="assets/img/logo.png">
</head>
<body>"""


def header(active=""):
    items = []
    for label, href, subs in NAV:
        cls = "has-sub" if subs else ""
        if label == active:
            cls += " is-active"
        sub = ""
        if subs:
            sub = '<ul class="sub-menu">' + "".join(
                f'<li><a href="{h}">{esc(t)}</a></li>' for t, h in subs) + "</ul>"
        items.append(f'<li class="{cls}"><a href="{href}">{esc(label)}</a>{sub}</li>')
    return f"""
<header class="site-header">
  <div class="header-inner">
    <a class="brand" href="index.html">
      <img src="assets/img/logo.png" alt="{esc(S['name'])}">
      <span class="brand-text">
        <span class="brand-name">{esc(S['name'])}</span>
        <span class="brand-name-bn">{esc(S['name_bn'])}</span>
      </span>
    </a>
    <div class="header-side">
      <div class="social-circles">
        <a href="#" aria-label="Facebook">{ICONS['facebook']}</a>
        <a href="#" aria-label="YouTube">{ICONS['youtube']}</a>
        <a href="#" aria-label="LinkedIn">{ICONS['linkedin']}</a>
        <a href="admin.html" aria-label="Admin" title="Admin dashboard"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="4" y="10" width="16" height="10" rx="2"/><path d="M8 10V7a4 4 0 018 0v3"/></svg></a>
      </div>
      <a class="btn-register" href="registration.html">Member Registration</a>
    </div>
  </div>
  <nav class="main-nav">
    <div class="nav-inner">
      <button class="nav-toggle" id="navToggle" aria-label="Menu">&#9776;</button>
      <ul class="nav-list" id="navList">
        {"".join(items)}
      </ul>
    </div>
  </nav>
</header>"""


def footer():
    links = "".join(
        f'<div class="footer-line"><a href="{u}" target="_blank" rel="noopener">{esc(t)}</a></div>'
        for t, u in EXTERNAL_LINKS[:4])
    return f"""
<footer class="site-footer">
  <div class="container">
    <div class="footer-main">
      <div>
        <h4>Contact Us</h4>
        <div class="footer-line">{ICONS['pin']}<span>{esc(S['address'])}</span></div>
        <div class="footer-line">{ICONS['phone']}<a href="tel:{esc(S['phone'])}">{esc(S['phone'])}</a></div>
        <div class="footer-line">{ICONS['mail']}<a href="mailto:{esc(S['email'])}">{esc(S['email'])}</a></div>
        <div class="footer-line">{ICONS['clock']}<span>{esc(S['hours'])}</span></div>
      </div>
      <div>
        <h4>Important Links</h4>
        {links}
      </div>
      <div>
        <h4>Payment</h4>
        <p style="margin:0 0 6px;font-size:14px">Membership fees can be paid at the association office.</p>
        <div class="pay-logos"><span>bKash</span><span>Nagad</span><span>Rocket</span></div>
      </div>
    </div>
  </div>
  <div class="footer-social">
    <a href="#" aria-label="Facebook">{ICONS['facebook']}</a>
    <a href="#" aria-label="YouTube">{ICONS['youtube']}</a>
    <a href="#" aria-label="LinkedIn">{ICONS['linkedin']}</a>
  </div>
  <div class="footer-bottom">
    <div class="container">
      <span>Copyright &copy; {S['year']} by {esc(S['name'])}</span>
      <span>Design and Develop by JBA IT Team &nbsp;·&nbsp; <a href="admin.html" style="color:#bfe0e4">Admin</a></span>
    </div>
  </div>
</footer>
<script src="assets/js/site.js"></script>
</body>
</html>"""


def sec(title, teal=False, extra=""):
    cls = "sec-title sec-title--teal" if teal else "sec-title"
    ex = f'<span class="sec-title__extra">{extra}</span>' if extra else ""
    return f'<div class="{cls}"><span>{esc(title)}</span>{ex}</div>'


def panel(title, inner, teal=False, cls=""):
    return f'<div class="panel {cls}">{sec(title, teal)}<div class="panel__body">{inner}</div></div>'


def search_widget(prefix=""):
    return f"""
<div class="search-row"><label for="{prefix}q">Name</label><input type="search" id="{prefix}q" placeholder="Name"></div>
<div class="search-row"><label for="{prefix}mid">Member ID</label><input type="search" id="{prefix}mid" placeholder="Member ID"></div>
<div class="search-row"><label for="{prefix}ph">Phone</label><input type="search" id="{prefix}ph" placeholder="Phone"></div>
<div class="search-row"><label for="{prefix}zilla">Zilla Name</label>
  <select id="{prefix}zilla"><option value="">Select Zilla</option>
  <option>Jhenaidah</option><option>Jessore</option><option>Magura</option><option>Kushtia</option><option>Dhaka</option></select>
</div>
<div class="search-actions"><button class="btn" type="button" data-search-go="members.html">Search</button></div>"""


def voter_widget():
    return """
<div class="search-row"><label for="voterId">Member ID</label><input type="text" id="voterId" placeholder="Member ID"></div>
<div class="search-actions"><button class="btn" type="button" data-voter-go>Search</button></div>"""


def notice_side_list(limit=6):
    rows = "".join(f"""
    <div class="list-row">
      <img src="assets/img/thumb-doc.png" alt="">
      <div>
        <p class="list-row__title"><a href="notice-detail.html">{esc(t)}</a></p>
        <span class="list-row__meta">{d}</span>
      </div>
    </div>""" for t, d, _ in NOTICES[:limit])
    return f'<div class="list-rows">{rows}</div>'


def sidebar(with_links=True, ):
    return f"""
<aside class="stack">
  {panel("Member Search", search_widget("s_"))}
  {panel("Search Voter No", voter_widget())}
  {panel("Notice", notice_side_list(5))}
  {panel("Important Links", '<div class="list-links">' + "".join(f'<a href="{u}" target="_blank" rel="noopener">{esc(t)}</a>' for t, u in EXTERNAL_LINKS) + '</div>') if with_links else ''}
</aside>"""


def person_card(p, lead=False):
    pid, name, role, comm, photo, *_ = p
    cls = "person-card person-card--lead" if lead else "person-card"
    return f"""
<a class="{cls}" href="member.html?id={pid}">
  <img src="assets/img/people/{photo}" alt="{esc(name)}" loading="lazy">
  <p class="person-card__name">{esc(name)}</p>
  <p class="person-card__role">{esc(role)}</p>
</a>"""


def content_payload():
    return json.dumps({
        "members": [{"id": p[0], "name": p[1], "role": p[2], "photo": p[4],
                     "phone": p[5], "email": p[6], "blood": p[7], "zilla": p[8],
                     "committee": p[3]} for p in PEOPLE + EX_MEMBERS + SUB_MEMBERS],
        "notices": [{"title": t, "date": d, "desc": x} for t, d, x in NOTICES],
        "news": [{"title": t, "date": d, "desc": x} for t, d, x in NEWS],
        "events": [{"title": t, "date": d, "desc": x} for t, d, x in EVENTS],
    }, ensure_ascii=False)


def page_shell(title, body, active="", show_hero=False, hero_sub="", wide=False):
    hero = ""
    if show_hero:
        hero = f"""
<section class="page-hero">
  <div class="container"><h1>{esc(title)}</h1>{"<p>"+esc(hero_sub)+"</p>" if hero_sub else ""}</div>
</section>"""
    payload = f'<script>window.CONTENT={content_payload()};</script>'
    return f"""{head(title + " | " + S['name'])}
{header(active)}
{hero}
<main class="page-wrap">
  {body if wide else '<div class="container">' + body + '</div>'}
</main>
{footer()}""".replace("</head>", payload + "\n</head>")


def write(name, content):
    path = os.path.join(OUT, name)
    os.makedirs(os.path.dirname(path) or OUT, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    return name


# ================================================================== pages
def page_home():
    slides = "".join(f"""
    <div class="hero-slide{' is-active' if i == 0 else ''}">
      <img src="assets/img/slide-{i+1}.jpg" alt="">
    </div>""" for i in range(3))

    counters = "".join(f"""
  <div class="counter">
    <span class="counter__icon">{ICONS[ic]}</span>
    <span><b class="counter__num">{n}</b><span class="counter__label">{esc(l)}</span></span>
  </div>""" for ic, (l, n, ic2) in zip(["person", "male", "female", "users", "users", "book"], COUNTERS))

    ec = PEOPLE[:15]
    leads = "".join(person_card(p, lead=True) for p in ec[:2])
    officers = "".join(person_card(p) for p in ec[2:9])
    members = "".join(person_card(p) for p in ec[9:])

    notice_rows = "".join(f"""
    <div class="list-row list-row--tight">
      <img src="assets/img/thumb-doc.png" alt="">
      <div><p class="list-row__title"><a href="notice.html">{esc(t)}</a></p>
      <span class="list-row__meta">{d}</span></div>
    </div>""" for t, d, _ in NOTICES)

    news_rows = "".join(f"""
    <div class="list-row list-row--tight">
      <img src="assets/img/news-{(i % 3) + 1}.jpg" alt="">
      <div><p class="list-row__title"><a href="news.html">{esc(t)}</a></p>
      <span class="list-row__meta">{d}</span></div>
    </div>""" for i, (t, d, _) in enumerate(NEWS))

    depts = "".join(f"""
    <a class="dept-tile" href="{u}">
      <img src="assets/img/{img}.jpg" alt="{esc(n)}">
      <span>{esc(n)}</span>
    </a>""" for n, img, u in [
        ("Finance Department", "dept-finance", "finance-department.html"),
        ("Library Department", "dept-library", "library.html"),
        ("Cultural Department", "dept-cultural", "cultural-department.html"),
        ("Sports Department", "dept-sports", "sports-department.html"),
    ])

    disciplines = "".join(
        f'<a class="chip-link" href="sub-committee.html">Discipline Committee #{i+1}</a>' for i in range(6))

    ev_title, ev_date = (EVENTS[0][0], EVENTS[0][1]) if EVENTS else ("No event", "")

    body = f"""
<section class="top-area">
  <div class="container">
    <div class="top-grid">
      <div class="hero">
        <div class="hero-slides" id="heroSlides">{slides}</div>
        <div class="hero-badge">
          <b>{esc(S['name'].upper())}</b>
          <small>EST. {esc(str(S['established']).split()[-1])}</small>
        </div>
        <div class="hero-ribbon">
          <span>To protect the public&rsquo;s rights</span>
          <span>To improve justice administration</span>
        </div>
        <button class="hero-nav hero-nav--prev" data-hero="prev" aria-label="Previous">&#8249;</button>
        <button class="hero-nav hero-nav--next" data-hero="next" aria-label="Next">&#8250;</button>
        <div class="hero-dots" id="heroDots"></div>
      </div>
      <div class="panel side-panel">
        {sec("Bangladesh")}
        <figure style="margin:0">
          <img src="assets/img/bd-shaheed-minar.jpg" alt="Shaheed Minar">
          <figcaption>{esc(S['address'])}</figcaption>
        </figure>
      </div>
    </div>
  </div>
  <div class="exclusive-wrap">
    <div class="container">
      <div class="exclusive-bar">
        <span class="exclusive-label">Exclusive:</span>
        <div class="marquee"><span>{esc(EYEBROW)}</span></div>
      </div>
    </div>
  </div>
</section>

<section class="counter-section">
  <div class="container"><div class="counter-grid">{counters}</div></div>
</section>

<section class="page-wrap">
  <div class="container">
    <div class="home-cols">
      <div class="home-col">
        {panel("Member Search", search_widget())}
        {panel("Search Voter No", voter_widget())}
        {panel("Notice", f'<div class="list-rows list-scroll">{notice_rows}</div>')}
        {panel("Event", f'''<a class="event-card" href="events.html">
            <img src="assets/img/news-1.jpg" alt="">
            <span class="event-card__time">Event date: {ev_date}</span>
            <b>{esc(ev_title)}</b></a>''')}
        {panel("News", f'<div class="list-rows">{news_rows}</div>')}
        <div class="chip-list">{disciplines}</div>
      </div>

      <div class="home-col">
        {panel("Executive Committee 2024-2025", f'<div class="people-grid people-grid--two">{leads}</div><div class="people-grid" style="margin-top:18px">{officers}</div><div class="people-grid" style="margin-top:18px">{members}</div>')}
      </div>

      <div class="home-col">
        {panel("President Speech", f'''<div class="speech">
            <img src="assets/img/people/p02.jpg" alt="">
            <p class="person-card__name">MD. KHORSHED MIAN ALAM</p>
            <p class="person-card__role">President</p>
            <p class="speech__text">The Jhenaidah Bar Association has served the cause of justice since 1883. Our members continue that tradition every day in the courts of Jhenaidah.</p>
            <a class="btn btn--sm" href="cec-message.html">Read More</a></div>''')}
        {panel("Secretary Speech", f'''<div class="speech">
            <img src="assets/img/people/p01.jpg" alt="">
            <p class="person-card__name">MD. SHAKIBUR RAHMAN</p>
            <p class="person-card__role">General Secretary</p>
            <p class="speech__text">We are working to modernise member services — digital records, a stronger library and welfare programmes for every member family.</p>
            <a class="btn btn--sm" href="cec-message.html">Read More</a></div>''')}
        {panel("Departments", f'<div class="dept-list">{depts}</div>')}
        {panel("Important Forms Download", '<div class="form-list">' + "".join(
            f'<a class="form-row" href="{u}"><span class="form-ico">{ICONS["download"]}</span><span>{esc(t)}</span></a>'
            for t, u in FORMS) + '</div>')}
        {panel("Important Links", '<div class="list-links">' + "".join(
            f'<a href="{u}" target="_blank" rel="noopener">{esc(t)}</a>' for t, u in EXTERNAL_LINKS) + '</div>')}
      </div>
    </div>
  </div>
</section>"""
    out = page_shell("Home", body, wide=True)
    return out.replace("<title>Home | ", "<title>").replace(
        '<meta name="description" content="Official website of Jhenaidah Bar Association.">',
        '<meta name="description" content="Official website of Jhenaidah Bar Association (ঝিনাইদহ জেলা আইনজীবী সমিতি), established 1883 — members, notices, news, committee and downloads.">')


def _pt(slug_):
    c = load_content().get("pages", {}).get(slug_, {})
    return c.get("title") or PAGE_DEFAULTS.get(slug_, ("Page", ""))[0]


def page_content(title, html_body, active="About", img=None, show_share=True):
    art = html_body
    if img:
        art = f'<div class="article-logo"><img src="assets/img/{img}" alt=""></div>' + art
    if show_share:
        art += f"""
<div class="article-share"><h3>Share</h3><div class="row">
  <a href="#" aria-label="Facebook">{ICONS['facebook']}</a>
  <a class="tw" href="#" aria-label="Twitter">{ICONS['twitter']}</a>
  <a class="wa" href="#" aria-label="WhatsApp">{ICONS['whatsapp']}</a>
  <a class="li" href="#" aria-label="LinkedIn">{ICONS['linkedin']}</a>
</div></div>"""
    body = f"""
<div class="two-col">
  <div>{panel(title, f'<article class="article">{art}</article>')}</div>
  {sidebar(with_links=False)}
</div>"""
    return page_shell(title, body, active)


def page_committee():
    leads = "".join(person_card(p, lead=True) for p in PEOPLE[:2])
    officers = "".join(person_card(p) for p in PEOPLE[2:9])
    members = "".join(person_card(p) for p in PEOPLE[9:15])
    menu = """<div class="side-menu">
      <a class="is-active" href="committee.html">Ad Hoc Committee 2024-2025</a>
      <a href="sub-committee.html">Sub Committee</a>
      <a href="ex-cec.html">Ex Executive Committee</a>
    </div>"""
    body = f"""
<div class="two-col" style="grid-template-columns:230px minmax(0,1fr) 260px">
  <div>{panel("Our Committee", menu)}</div>
  <div>{panel("Ad Hoc Committee 2024-2025", f'<div class="people-grid people-grid--two">{leads}</div><div class="people-grid" style="margin-top:20px">{officers}</div><div class="people-grid" style="margin-top:20px">{members}</div>')}</div>
  <aside class="stack">
    {panel("Member Search", search_widget("c_"))}
    {panel("Search Voter No", voter_widget())}
    {panel("Notice", notice_side_list(4))}
  </aside>
</div>"""
    return page_shell("Committee", body, "Committee")


def page_people_grid(title, people, active="Committee", menu_active="committee.html"):
    cards = "".join(person_card(p) for p in people)
    menu = f"""<div class="side-menu">
      <a class="{'is-active' if menu_active == 'committee.html' else ''}" href="committee.html">Ad Hoc Committee 2024-2025</a>
      <a class="{'is-active' if menu_active == 'sub-committee.html' else ''}" href="sub-committee.html">Sub Committee</a>
      <a class="{'is-active' if menu_active == 'ex-cec.html' else ''}" href="ex-cec.html">Ex Executive Committee</a>
    </div>"""
    body = f"""
<div class="two-col" style="grid-template-columns:230px minmax(0,1fr) 260px">
  <div>{panel("Our Committee", menu)}</div>
  <div>{panel(title, f'<div class="people-grid">{cards}</div>')}</div>
  <aside class="stack">{panel("Member Search", search_widget("p_"))}{panel("Notice", notice_side_list(4))}</aside>
</div>"""
    return page_shell(title, body, active)


def page_members():
    cards = "".join(person_card(p) for p in PEOPLE)
    data = json.dumps([{
        "id": p[0], "name": p[1], "role": p[2], "photo": p[4],
        "phone": p[5], "email": p[6], "blood": p[7], "zilla": p[8],
    } for p in PEOPLE + EX_MEMBERS + SUB_MEMBERS])
    body = f"""
<div class="two-col">
  <div>
    <div class="panel">
      {sec("Member Directory", extra="Showing 1-24 of 24")}
      <div class="panel__body">
        <div class="form-grid" style="margin-bottom:14px">
          <div class="field"><label>Name / Member ID / Mobile</label><input type="search" id="mQ" placeholder="e.g. 10001 or advocate name"></div>
          <div class="field"><label>Zilla</label><select id="mZilla"><option value="">All Zilla</option><option>Jhenaidah</option><option>Jessore</option><option>Magura</option><option>Kushtia</option></select></div>
          <div class="field"><label>Blood Group</label><select id="mBlood"><option value="">All Groups</option><option>A+</option><option>A-</option><option>B+</option><option>B-</option><option>AB+</option><option>AB-</option><option>O+</option><option>O-</option></select></div>
        </div>
        <div class="people-grid" id="memberGrid">{cards}</div>
        <div class="pagination"><span class="is-active">1</span><a href="#">2</a><a href="#">&raquo;</a></div>
      </div>
    </div>
  </div>
  {sidebar()}
</div>"""
    out = page_shell("Member Directory", body, "Member")
    return out.replace("<body>", f'<body>\n<script>window.MEMBERS={data};</script>')


def page_member_detail():
    body = """
<div class="two-col">
  <div id="profileRoot"></div>
  <aside class="stack">
    <div class="panel"><div class="sec-title"><span>Member Search</span></div><div class="panel__body">
      <div class="search-row"><label>Name</label><input type="search" placeholder="Name"></div>
      <div class="search-row"><label>Member ID</label><input type="search" placeholder="Member ID"></div>
      <div class="search-row"><label>Phone</label><input type="search" placeholder="Phone"></div>
      <div class="search-actions"><a class="btn" href="members.html">Search</a></div>
    </div></div>
    <div class="panel"><div class="sec-title"><span>Notice</span></div><div class="panel__body" style="padding:0">
      <div class="list-rows">__NOTICE__</div>
    </div></div>
  </aside>
</div>"""
    rows = "".join(f'<div class="list-row"><img src="assets/img/thumb-doc.png" alt=""><div><p class="list-row__title"><a href="notice-detail.html">{esc(t)}</a></p><span class="list-row__meta">{d}</span></div></div>' for t, d, _ in NOTICES[:5])
    body = body.replace("__NOTICE__", rows)
    out = page_shell("Member Profile", body, "Member")
    data = json.dumps([{
        "id": p[0], "name": p[1], "role": p[2], "photo": p[4],
        "phone": p[5], "email": p[6], "blood": p[7], "zilla": p[8], "committee": p[3],
    } for p in PEOPLE + EX_MEMBERS + SUB_MEMBERS])
    return out.replace("</body>", f"<script>window.MEMBERS={data};</script>\n</body>")


def page_notice_list():
    rows = "".join(f"""
    <tr>
      <td class="idx">{i+1}</td>
      <td><a href="notice-detail.html">{esc(t)}</a></td>
      <td><a class="btn btn--sm btn--green" href="#">Download {ICONS['download']}</a></td>
      <td>{d}</td>
      <td><a class="btn btn--sm btn--blue" href="notice-detail.html">View</a></td>
    </tr>""" for i, (t, d, _) in enumerate(NOTICES))
    body = f"""
<div class="two-col">
  <div class="panel">
    {sec("Notice")}
    <table class="data-table">
      <thead><tr><th class="idx">#</th><th>Notice Title</th><th style="width:130px">Attachment</th><th style="width:110px">Date</th><th style="width:80px">View</th></tr></thead>
      <tbody id="noticeRows">{rows}</tbody>
    </table>
    <div class="pagination"><span class="is-active">1</span><a href="#">2</a><a href="#">3</a><a href="#">&raquo;</a><a href="#">Last</a></div>
  </div>
  {sidebar()}
</div>"""
    return page_shell("Notice", body, "Notice")


def page_notice_detail():
    rows = "".join(f"""
    <div class="panel" style="margin-bottom:14px">
      <div class="sec-title"><span>Notice {i+1}</span></div>
      <div class="panel__body">
        <h3 style="font-size:17px;margin-bottom:6px">{esc(t)}</h3>
        <div class="article-meta"><span>{d}</span><span>Attachment: PDF</span></div>
        <p>{esc(desc)}</p>
        <a class="btn btn--sm btn--green" href="#">Download {ICONS['download']}</a>
      </div>
    </div>""" for i, (t, d, desc) in enumerate(NOTICES[:3]))
    body = f"""
<div class="two-col">
  <div>{panel("Notice Details", '<div class="article"><h2 style="margin-top:0">' + esc(NOTICES[0][0]) + '</h2><div class="article-meta"><span>' + NOTICES[0][1] + '</span></div><p>' + esc(NOTICES[0][2]) + '</p><a class="btn btn--sm btn--green" href="#">Download attachment</a></div>')}
  <div style="margin-top:22px">{sec("More Notices")}<div class="panel"><div class="panel__body" style="padding:0">{rows}</div></div></div>
  </div>
  {sidebar()}
</div>"""
    return page_shell("Notice", body, "Notice")


def page_news_list():
    cards = "".join(f"""
    <div class="list-row" style="grid-template-columns:150px minmax(0,1fr);padding:14px 16px">
      <img src="assets/img/news-{(i % 3) + 1}.jpg" alt="" style="width:150px;height:100px">
      <div>
        <p class="list-row__title" style="font-size:16px"><a href="news-detail.html">{esc(t)}</a></p>
        <span class="list-row__meta">{d}</span>
        <p style="font-size:14px;color:#5b6b74;margin:6px 0 0">{esc(desc)}</p>
      </div>
    </div>""" for i, (t, d, desc) in enumerate(NEWS))
    body = f"""
<div class="two-col">
  <div>{panel("News", f'<div class="list-rows" id="newsRows">{cards}</div>')}
      <div class="pagination"><span class="is-active">1</span><a href="#">2</a><a href="#">&raquo;</a></div></div>
  {sidebar()}
</div>"""
    return page_shell("News", body, "News")


def page_news_detail():
    t, d, desc = NEWS[0]
    article = f"""
<div class="article">
  <img src="assets/img/news-1.jpg" alt="" style="border-radius:4px;width:100%;height:300px;object-fit:cover">
  <div class="article-meta"><span>{d}</span><span>News</span></div>
  <p>{esc(desc)}</p>
  <p>The association continues to expand services for its members. Further details are available from the association office during office hours.</p>
  <a class="btn btn--sm btn--ghost" href="news.html">&larr; Back to News</a>
</div>"""
    body = f"""
<div class="two-col">
  <div>{panel("News Details", article)}</div>
  {sidebar()}
</div>"""
    return page_shell("News", body, "News")


def page_events():
    rows = "".join(f"""
    <tr>
      <td><img src="assets/img/news-{(i % 3) + 1}.jpg" alt="" style="width:90px;height:60px;object-fit:cover"></td>
      <td><a href="events.html">{esc(t)}</a></td>
      <td>{d}</td>
      <td>{esc(desc[:60])}…</td>
      <td><a class="btn btn--sm btn--blue" href="events.html">View</a></td>
    </tr>""" for i, (t, d, desc) in enumerate(EVENTS))
    body = f"""
<div class="two-col">
  <div class="panel">
    {sec("Events")}
    <table class="data-table">
      <thead><tr><th style="width:110px">Image</th><th>Title</th><th style="width:130px">Event Date</th><th>Details</th><th style="width:80px">View</th></tr></thead>
      <tbody id="eventRows">{rows}</tbody>
    </table>
  </div>
  {sidebar()}
</div>"""
    return page_shell("Events", body, "Events")


def page_gallery():
    imgs = GALLERY_IMAGES or ["slide-1.jpg", "slide-2.jpg", "slide-3.jpg"]
    captions = [e[0] for e in EVENTS] + [n[0] for n in NEWS] + ["Association programme"] * 6
    albums = []
    per = 4
    for i in range(0, min(len(imgs), 24), 3):
        chunk = imgs[i:i + 3] or imgs[:1]
        cap = captions[(i // 3) % len(captions)] if captions else "Association programme"
        albums.append((chunk[0], len(chunk) + 2, cap))
    cards = "".join(f"""
    <a class="album" href="assets/img/{cover}" target="_blank" rel="noopener">
      <span class="album__count">{cnt} Photo</span>
      <img src="assets/img/{cover}" alt="">
      <span class="album__cap">{esc(cap)}</span>
    </a>""" for cover, cnt, cap in albums)
    body = f"""
<div class="two-col">
  <div>{panel("Photo Gallery", f'<div class="album-grid">{cards}</div><div class="pagination"><span class="is-active">1</span><a href="#">2</a><a href="#">3</a><a href="#">&raquo;</a><a href="#">Last</a></div>')}</div>
  {sidebar()}
</div>"""
    return page_shell("Photo Gallery", body, "Gallery")


def page_videos():
    cells = "".join(f"""
    <figure class="video-card" style="margin:0">
      <div class="video-thumb"><img src="assets/img/slide-{(i % 3) + 1}.jpg" alt=""></div>
      <figcaption>{esc(t)}</figcaption>
    </figure>""" for i, t in enumerate(["Annual General Meeting 2026", "Members' orientation programme", "Cultural evening 2026"]))
    body = f"""
<div class="two-col">
  <div>{panel("Video Gallery", f'<div class="video-grid">{cells}</div>')}</div>
  {sidebar()}
</div>"""
    return page_shell("Video Gallery", body, "Gallery")


def page_contact():
    body = f"""
<div class="contact-grid">
  <div class="panel">
    {sec("Address")}
    <div class="panel__body address-box">
      <div class="addr-row">{ico('pin')}<span>{esc(S['address'])}</span></div>
      <div class="addr-row">{ico('phone')}<span>{esc(S['phone'])}</span></div>
      <div class="addr-row">{ico('clock')}<span>{esc(S['hours'])}</span></div>
      <div class="addr-row">{ico('mail')}<span>{esc(S['email'])}</span></div>
      <div class="addr-row">{ico('globe')}<span>{esc(S['website'])}</span></div>
    </div>
  </div>
  <div class="panel">
    {sec("Contact Form")}
    <div class="panel__body">
      <form id="contactForm" class="vform">
        <div class="vrow"><label>Name <b>*</b>:</label><input type="text" required></div>
        <div class="vrow"><label>E-Mail <b>*</b>:</label><input type="email" required></div>
        <div class="vrow"><label>Subject <b>*</b>:</label><input type="text" required></div>
        <div class="vrow"><label>Message <b>*</b>:</label><textarea rows="5" required></textarea></div>
        <div class="vrow vrow--btn"><button class="btn" type="submit">Send {ICONS['send']}</button></div>
        <div id="contactMsg" style="margin-top:8px"></div>
      </form>
    </div>
  </div>
</div>
<div class="panel" style="margin-top:24px">
  {sec("Google Map")}
  <div class="map-wrap"><iframe title="Association location" src="https://maps.google.com/maps?q=Jhenaidah%2C%20Bangladesh&z=14&output=embed" loading="lazy"></iframe></div>
</div>"""
    return page_shell("Contact", body, "Contact")


def page_registration():
    body = f"""
<div class="two-col">
  <div class="form-card">
    {sec("Registration Form")}
    <div class="steps">
      <span class="is-active"><i>1</i>Personal Information</span>
      <span><i>2</i>Address Information</span>
      <span><i>3</i>Bar and Education</span>
      <span><i>4</i>Photo and File</span>
    </div>
    <div class="form-card__body">
      <div class="form-note">
        <b>আবেদন ফরমের সাথে সংযুক্তিঃ</b>
        {REG_CHECKLIST}
      </div>
      <form id="regForm" style="margin-top:18px">
        <div class="form-grid">
          <div class="field"><label>Name (Bangla)</label><input type="text" required></div>
          <div class="field"><label>Name (English)</label><input type="text" required></div>
          <div class="field"><label>Father Name (Bangla)</label><input type="text"></div>
          <div class="field"><label>Father Name (English)</label><input type="text"></div>
          <div class="field"><label>Mother Name</label><input type="text"></div>
          <div class="field"><label>Gender</label><select><option>Select Gender</option><option>Male</option><option>Female</option><option>Other</option></select></div>
          <div class="field"><label>NID No</label><input type="text"></div>
          <div class="field"><label>Birth Date</label><input type="date"></div>
          <div class="field"><label>Religion</label><select><option>Select Religion</option><option>Islam</option><option>Hindu</option><option>Buddhist</option><option>Christian</option></select></div>
          <div class="field"><label>Blood Group</label><select><option>Select Blood Group</option><option>A+</option><option>A-</option><option>B+</option><option>B-</option><option>AB+</option><option>AB-</option><option>O+</option><option>O-</option></select></div>
          <div class="field"><label>Email</label><input type="email"></div>
          <div class="field"><label>Phone (11 digit)</label><input type="tel" placeholder="01XXXXXXXXX"></div>
          <div class="field"><label>WhatsApp Number</label><input type="tel"></div>
          <div class="field"><label>Nominee Name</label><input type="text"></div>
          <div class="field"><label>Relation with Nominee</label><input type="text"></div>
          <div class="field"><label>Nominee NID</label><input type="text"></div>
        </div>
        <div class="form-actions">
          <button class="btn btn--green" type="submit">Next</button>
        </div>
        <div id="regMsg" style="margin-top:12px"></div>
      </form>
    </div>
  </div>
  {sidebar()}
</div>"""
    return page_shell("Member Registration", body, "Member")


def page_office_staff():
    rows = "".join(f"""
    <tr><td class="idx">{i+1}</td><td>{esc(n)}</td><td>{esc(role)}</td><td>{esc(ph)}</td><td>{esc(S['email'])}</td></tr>"""
    for i, (n, role, ph, _) in enumerate(OFFICE_STAFF))
    body = f"""
<div class="two-col">
  <div class="panel">
    {sec("Office Staff")}
    <table class="data-table">
      <thead><tr><th class="idx">#</th><th>Name</th><th>Designation</th><th>Phone</th><th>E-mail</th></tr></thead>
      <tbody>{rows}</tbody>
    </table>
  </div>
  {sidebar()}
</div>"""
    return page_shell("Office Staff", body, "Office Staff")


def page_apprentice():
    body = f"""
<div class="two-col">
  <div class="form-card">
    {sec("Apprentice Application")}
    <div class="form-card__body">
      <p>A pupil/Apprentice may apply for enrolment under a member advocate of this association. Please complete the form below and attach the required documents.</p>
      <form>
        <div class="form-grid">
          <div class="field"><label>Applicant Name</label><input type="text" required></div>
          <div class="field"><label>Father's Name</label><input type="text"></div>
          <div class="field"><label>Enrolment No</label><input type="text"></div>
          <div class="field"><label>Mobile</label><input type="tel"></div>
          <div class="field"><label>E-mail</label><input type="email"></div>
          <div class="field"><label>Guide Advocate (Member ID)</label><input type="text"></div>
          <div class="field"><label>University / Law College</label><input type="text"></div>
          <div class="field"><label>Passing Year</label><input type="text"></div>
        </div>
        <button class="btn" type="submit">Submit Application</button>
      </form>
    </div>
  </div>
  {sidebar()}
</div>"""
    return page_shell("Apprentice", body, "Apprentice")


def page_voter_search():
    body = f"""
<div class="two-col">
  <div class="panel">
    {sec("Search Voter No")}
    <div class="panel__body">
      <p>Enter a member ID to open the voter profile of that member.</p>
      <div class="search-row"><label for="voterId">Member ID</label><input type="text" id="voterId" placeholder="e.g. 10001"></div>
      <div class="search-actions"><button class="btn" data-voter-go>Search</button></div>
      <div id="voterResult" style="margin-top:16px"></div>
    </div>
  </div>
  {sidebar()}
</div>"""
    return page_shell("Search Voter No", body, "Member")


def page_voter_list():
    rows = "".join(f"""
    <tr><td class="idx">{i+1}</td><td>{esc(p[0])}</td><td><a href="member.html?id={p[0]}">{esc(p[1])}</a></td><td>{esc(p[2])}</td><td>{esc(p[8])}</td></tr>"""
    for i, p in enumerate(PEOPLE))
    body = f"""
<div class="two-col">
  <div class="panel">
    {sec("Voter List")}
    <table class="data-table">
      <thead><tr><th class="idx">#</th><th>Member ID</th><th>Name</th><th>Designation</th><th>Zilla</th></tr></thead>
      <tbody>{rows}</tbody>
    </table>
  </div>
  {sidebar()}
</div>"""
    return page_shell("Voter List", body, "Election")


def page_election_commission():
    rows = "".join(f"""
    <tr><td class="idx">{i+1}</td><td>{esc(n)}</td><td>{esc(role)}</td><td>{esc(ph)}</td></tr>""" for i, (n, role, ph) in enumerate([
        ("MD. ABDUL KARIM", "Chief Election Commissioner", "01711-000301"),
        ("MD. SHAFIQUL ISLAM", "Election Commissioner", "01711-000302"),
        ("SALMA BEGUM", "Election Commissioner", "01711-000303"),
    ]))
    body = f"""
<div class="two-col">
  <div class="panel">
    {sec("Election Commission")}
    <div class="panel__body" style="padding-bottom:0">
      <p>The Election Commission conducts the election of the Executive Committee in accordance with the constitution of the association.</p>
    </div>
    <table class="data-table">
      <thead><tr><th class="idx">#</th><th>Name</th><th>Designation</th><th>Phone</th></tr></thead>
      <tbody>{rows}</tbody>
    </table>
  </div>
  {sidebar()}
</div>"""
    return page_shell("Election Commission", body, "Election")


def page_cec_message():
    body = f"""
<div class="two-col">
  <div>{panel("CEC Message", f'''<article class="article">
    <div style="text-align:center"><img src="assets/img/people/p04.jpg" alt="" style="width:150px;height:150px;object-fit:cover;border-radius:50%">
      <p class="profile-name" style="margin-top:12px">MD. ABDUL KARIM</p><p class="profile-sub">Chief Election Commissioner</p></div>
    <p>It is my privilege to serve as Chief Election Commissioner of the Jhenaidah Bar Association. The commission is committed to conducting a free, fair and transparent election of the Executive Committee.</p>
    <p>Every member entitled to vote will be able to exercise that right without hindrance. The commission publishes the voter list and the election schedule in advance so that members can verify their particulars.</p>
  </article>''')}</div>
  {sidebar()}
</div>"""
    return page_shell("CEC Message", body, "Election")


def page_ex_cec():
    rows = "".join(f"""
    <tr><td class="idx">{i+1}</td><td>{esc(n)}</td><td>{esc(role)}</td><td>{esc(yr)}</td></tr>"""
    for i, (n, role, yr) in enumerate([
        ("MD. ABDUL KARIM", "Chief Election Commissioner", "2018-2019"),
        ("MD. SHAFIQUL ISLAM", "Election Commissioner", "2018-2019"),
        ("SALMA BEGUM", "Election Commissioner", "2020-2021"),
    ]))
    body = f"""
<div class="two-col">
  <div class="panel">
    {sec("Ex CEC")}
    <table class="data-table">
      <thead><tr><th class="idx">#</th><th>Name</th><th>Designation</th><th>Tenure</th></tr></thead>
      <tbody>{rows}</tbody>
    </table>
  </div>
  {sidebar()}
</div>"""
    return page_shell("Ex CEC", body, "Election")


def page_login():
    body = f"""
<div class="two-col" style="grid-template-columns:minmax(0,1fr) 260px">
  <div class="form-card" style="max-width:520px">
    {sec("Member Login")}
    <div class="form-card__body">
      <p>Members can sign in to view their profile and update contact details.</p>
      <form id="loginForm">
        <div class="field"><label>Member ID</label><input type="text" required></div>
        <div class="field"><label>Password</label><input type="password" required></div>
        <button class="btn btn--block" type="submit">Sign In</button>
        <div id="loginMsg" style="margin-top:12px"></div>
      </form>
      <p style="margin-top:16px;font-size:14px;color:#5b6b74">Not registered yet? <a href="registration.html">Apply for membership</a>.</p>
    </div>
  </div>
  {sidebar()}
</div>"""
    return page_shell("Member Login", body, "Member")


def page_404():
    body = """
<div class="two-col">
  <div class="panel"><div class="sec-title"><span>Page Not Found</span></div>
    <div class="panel__body" style="text-align:center;padding:50px 20px">
      <h1 style="font-size:64px;color:#4AAAD8;margin:0">404</h1>
      <p>The page you are looking for does not exist or has been moved.</p>
      <a class="btn" href="index.html">Back to Home</a>
    </div>
  </div>
  __SIDEBAR__
</div>"""
    return page_shell("404 Not Found", body.replace("__SIDEBAR__", sidebar()))


# =================================================================== build

def page_admin():
    head_html = head("Admin Dashboard | " + S['name']).replace(
        "</head>", '<link rel="stylesheet" href="assets/css/admin.css">\n</head>')
    return f"""{head_html}
<div id="adminApp"></div>
<script src="assets/js/admin.js"></script>
</body>
</html>""".replace("<head>", f'<head>\n<script>window.CONTENT={content_payload()};</script>')


def main():
    apply_content()
    pages = {}
    pages["index.html"] = page_home()
    pages["about.html"] = page_content(_pt("about"), ABOUT_HTML, "About", img="logo.png")
    pages["history.html"] = page_content(_pt("history"), HISTORY_HTML, "About", img="logo.png")
    pages["mission.html"] = page_content(_pt("mission"), MISSION_HTML, "About")
    pages["constitution.html"] = page_content(_pt("constitution"), CONSTITUTION_HTML, "About")
    pages["activities.html"] = page_content(_pt("activities"), ACTIVITIES_HTML, "About")
    pages["library.html"] = page_content(_pt("library"), LIBRARY_HTML, "About", img=None)
    pages["finance-department.html"] = page_content(_pt("finance-department"), FINANCE_HTML, "About")
    pages["cultural-department.html"] = page_content(_pt("cultural-department"), CULTURAL_HTML, "About")
    pages["sports-department.html"] = page_content(_pt("sports-department"), SPORTS_HTML, "About")
    pages["committee.html"] = page_committee()
    pages["sub-committee.html"] = page_people_grid("Sub Committee", SUB_MEMBERS, "Committee", "sub-committee.html")
    pages["ex-cec.html"] = page_people_grid("Ex Executive Committee", EX_MEMBERS, "Committee", "ex-cec.html")
    pages["members.html"] = page_members()
    pages["member.html"] = page_member_detail()
    pages["notice.html"] = page_notice_list()
    pages["notice-detail.html"] = page_notice_detail()
    pages["news.html"] = page_news_list()
    pages["news-detail.html"] = page_news_detail()
    pages["events.html"] = page_events()
    pages["photo-gallery.html"] = page_gallery()
    pages["video-gallery.html"] = page_videos()
    pages["contact.html"] = page_contact()
    pages["registration.html"] = page_registration()
    pages["office-staff.html"] = page_office_staff()
    pages["apprentice.html"] = page_apprentice()
    pages["voter-search.html"] = page_voter_search()
    pages["voter-list.html"] = page_voter_list()
    pages["election-commission.html"] = page_election_commission()
    pages["cec-message.html"] = page_cec_message()
    pages["ex-cec-commission.html"] = page_ex_cec()
    pages["login.html"] = page_login()
    pages["404.html"] = page_404()
    pages["admin.html"] = page_admin()

    written = [write(n, html_text) for n, html_text in pages.items()]
    print("wrote", len(written), "pages")
    for n in sorted(written):
        print("  ", n)


if __name__ == "__main__":
    save_defaults_file()
    main()
