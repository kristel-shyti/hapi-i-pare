"""
Hapi i parë — Full-Stack FastAPI Server & Interactive Bilingual Web Application
-------------------------------------------------------------------------------
Created by Team 8 (Kristel Shyti & Livia Hada)
Deployable directly to Render, Railway, or Docker with zero extra folders.
Serves both the REST API (/api/opportunities, /api/match, /api/health, /docs)
and the complete interactive futuristic frontend at the root URL (/).
"""

from typing import List, Optional, Dict, Any
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
import uvicorn

# ==============================================================================
# 1. INITIALIZE FASTAPI APP & CORS
# ==============================================================================
app = FastAPI(
    title="Hapi i parë API & Web App",
    description="Bilingual Student Opportunity Matching Platform in Albania (ALL)",
    version="2.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==============================================================================
# 2. DATA MODELS & CURATED ALBANIAN OPPORTUNITIES DATASET
# ==============================================================================
class StudentProfileRequest(BaseModel):
    name: str = "Kristel Shyti"
    university: str = "AATT University"
    field: str = "Computing and Information Technologies"
    year: int = 3
    city: str = "Tirana"
    interests: List[str] = ["Cloud & Networks", "AI & Data", "Web & App Dev", "Cybersecurity"]
    hobbies: List[str] = ["Hackathons", "Chess", "Photography"]


OPPORTUNITIES: List[Dict[str, Any]] = [
    {
        "id": "opp-cit-1",
        "titleEn": "Cloud Infrastructure & IT Systems Intern",
        "titleSq": "Praktikant i Infrastrukturës Cloud & Sistemeve IT",
        "orgEn": "One Albania Tech & Cloud Center",
        "orgSq": "Qendra Teknologjike & Cloud One Albania",
        "category": "internship",
        "field": "Computing and Information Technologies",
        "eligibleYears": [2, 3, 4],
        "tags": ["Cloud & Networks", "Cybersecurity", "Web & App Dev", "Hackathons"],
        "city": "Tirana",
        "mode": "Hybrid",
        "payAll": 68000,
        "payLabelEn": "68,000 ALL / month",
        "payLabelSq": "68,000 ALL / muaj",
        "daysLeft": 4,
        "imageUrl": "https://images.unsplash.com/photo-1558494949-ef010cbdcc31?auto=format&fit=crop&w=900&q=80",
        "workplaceEn": "Cloud Operations & Server Lab • Tirana",
        "workplaceSq": "Laboratori Cloud & Serverëve • Tiranë",
        "descEn": "Manage enterprise cloud servers, network routing, and automated Linux deployments inside Albania's leading telecom tech hub.",
        "descSq": "Menaxho serverë cloud të ndërmarrjes, rrjetet dhe sistemet Linux në qendrën kryesore teknologjike në Shqipëri.",
        "bulletsEn": [
            "68,000 ALL monthly stipend + Cisco & AWS certification vouchers",
            "Modern collaborative engineering floor in Tirana + 2 remote days",
            "Designed for Computing and Information Technologies students"
        ],
        "bulletsSq": [
            "Pagesë mujore 68,000 ALL + kuponë certifikimi Cisco & AWS",
            "Ambient modern inxhinierik në Tiranë + 2 ditë punë nga shtëpia",
            "Përshtatur për studentët e Kompjuterikës & Teknologjisë së Informacionit"
        ]
    },
    {
        "id": "opp-1",
        "titleEn": "AI & React Software Engineering Intern",
        "titleSq": "Praktikant Inxhinier AI & React",
        "orgEn": "Lufthansa Industry Solutions Albania",
        "orgSq": "Lufthansa Industry Solutions Shqipëri",
        "category": "internship",
        "field": "Computer Science & AI",
        "eligibleYears": [2, 3, 4],
        "tags": ["AI & Data", "Web & App Dev", "Hackathons", "Chess"],
        "city": "Tirana",
        "mode": "Hybrid",
        "payAll": 65000,
        "payLabelEn": "65,000 ALL / month",
        "payLabelSq": "65,000 ALL / muaj",
        "daysLeft": 5,
        "imageUrl": "https://images.unsplash.com/photo-1497366216548-37526070297c?auto=format&fit=crop&w=900&q=80",
        "workplaceEn": "Agile Software Studio • Tirana",
        "workplaceSq": "Studio Agile e Softuerit • Tiranë",
        "descEn": "Build smart aviation web dashboards using React and AI tools alongside senior European engineers in Tirana.",
        "descSq": "Ndërto panele inteligjente web duke përdorur React dhe mjete AI krah inxhinierëve europianë në Tiranë.",
        "bulletsEn": [
            "Paid monthly stipend of 65,000 ALL + mentorship",
            "Hybrid schedule (3 days Tirana hub, 2 days Remote)",
            "Hands-on work with React, APIs, and AI assistants"
        ],
        "bulletsSq": [
            "Pagesë mujore 65,000 ALL + mentorim",
            "Orar hibrid (3 ditë në zyrë në Tiranë, 2 ditë Remote)",
            "Punë praktike me React, API dhe asistentë AI"
        ]
    },
    {
        "id": "opp-cit-2",
        "titleEn": "Cybersecurity & SOC Analyst Trainee",
        "titleSq": "Praktikant i Sigurisë Kibernetike & Analist SOC",
        "orgEn": "Raiffeisen Bank Digital Security Lab",
        "orgSq": "Laboratori i Sigurisë Digjitale Raiffeisen Bank",
        "category": "internship",
        "field": "Computing and Information Technologies",
        "eligibleYears": [2, 3, 4],
        "tags": ["Cybersecurity", "Cloud & Networks", "Fintech", "Chess"],
        "city": "Tirana",
        "mode": "Onsite",
        "payAll": 62000,
        "payLabelEn": "62,000 ALL / month",
        "payLabelSq": "62,000 ALL / muaj",
        "daysLeft": 7,
        "imageUrl": "https://images.unsplash.com/photo-1550751827-4bd374c3f58b?auto=format&fit=crop&w=900&q=80",
        "workplaceEn": "Cyber Defense Command Center • Tirana",
        "workplaceSq": "Qendra e Mbrojtjes Kibernetike • Tiranë",
        "descEn": "Monitor real-time threat intelligence, firewall defenses, and banking network security inside a high-tech SOC workspace.",
        "descSq": "Monitoro kërcënimet kibernetike në kohë reale dhe sigurinë e rrjetit bankar në një qendër moderne SOC.",
        "bulletsEn": [
            "62,000 ALL / month paid traineeship with dual-monitor SOC desk",
            "Hands-on incident response & network defense simulations",
            "Direct career path into IT Security engineering"
        ],
        "bulletsSq": [
            "Pagesë 62,000 ALL / muaj në stacion pune modern SOC",
            "Simulime praktike të mbrojtjes së rrjetit",
            "Mundësi direkte punësimi në sigurinë IT"
        ]
    },
    {
        "id": "opp-3",
        "titleEn": "Piramida Youth AI & Startup Hackathon",
        "titleSq": "Hackathon-i Rinor i AI & Startup-eve te Piramida",
        "orgEn": "EU4Innovation & Bashkia Tiranë",
        "orgSq": "EU4Innovation & Bashkia Tiranë",
        "category": "competition",
        "field": "Computing and Information Technologies",
        "eligibleYears": [1, 2, 3, 4],
        "tags": ["AI & Data", "Startups", "Hackathons", "UI/UX Design", "Gaming"],
        "city": "Tirana",
        "mode": "Onsite",
        "payAll": 300000,
        "payLabelEn": "300,000 ALL 1st Prize",
        "payLabelSq": "300,000 ALL Çmimi i Parë",
        "daysLeft": 4,
        "imageUrl": "https://images.unsplash.com/photo-1504384308090-c894fdcc538d?auto=format&fit=crop&w=900&q=80",
        "workplaceEn": "Piramida Innovation Arena • Tirana",
        "workplaceSq": "Arena e Inovacionit Piramida • Tiranë",
        "descEn": "48-hour weekend buildathon at Piramida Tirana! Form a student team, build an AI or IT prototype, and win cash prizes.",
        "descSq": "48 orë krijimtari në fundjavë te Piramida e Tiranës! Formo një ekip studentësh, ndërto një prototip dhe fito çmime.",
        "bulletsEn": [
            "300,000 ALL top prize + free workspace at Piramida",
            "Free food, mentors from Google & European startups",
            "No prior hackathon experience needed — beginners welcome!"
        ],
        "bulletsSq": [
            "300,000 ALL çmimi i parë + zyrë falas te Piramida",
            "Ushqim falas dhe mentorë nga Google & startup-e europiane",
            "Nuk kërkohet eksperiencë e mëparshme — fillestarët të mirëpritur!"
        ]
    },
    {
        "id": "opp-4",
        "titleEn": "Women in Tech & Digital Excellence Scholarship",
        "titleSq": "Bursa Gratë në Teknologji & Ekselencë Digjitale",
        "orgEn": "Vodafone Albania Foundation",
        "orgSq": "Fondacioni Vodafone Albania",
        "category": "scholarship",
        "field": "Computing and Information Technologies",
        "eligibleYears": [1, 2, 3, 4],
        "tags": ["Cloud & Networks", "AI & Data", "Web & App Dev", "Volunteering"],
        "city": "Remote",
        "mode": "Remote",
        "payAll": 180000,
        "payLabelEn": "180,000 ALL Grant",
        "payLabelSq": "180,000 ALL Bursë",
        "daysLeft": 11,
        "imageUrl": "https://images.unsplash.com/photo-1522202176988-66273c2fd55f?auto=format&fit=crop&w=900&q=80",
        "workplaceEn": "Vodafone Digital Campus & Virtual Lab",
        "workplaceSq": "Kampusi Digjital Vodafone & Laboratori Virtual",
        "descEn": "Merit scholarship supporting talented university students in IT & STEM with tuition funding and 1-on-1 tech coaching.",
        "descSq": "Bursë merite që mbështet studentet e talentuara në IT & STEM me financim studimesh dhe mentorim lidershipi.",
        "bulletsEn": [
            "180,000 ALL direct academic grant",
            "1-on-1 mentorship with Vodafone engineering leads",
            "100% online application — takes 15 minutes"
        ],
        "bulletsSq": [
            "180,000 ALL grant i drejtpërdrejtë akademik",
            "Mentorim individual me drejtuesit e inxhinierisë në Vodafone",
            "Aplikim 100% online — zgjat vetëm 15 minuta"
        ]
    },
    {
        "id": "opp-2",
        "titleEn": "Digital Banking & Fintech Innovation Intern",
        "titleSq": "Praktikant i Inovacionit Digjital & Fintech",
        "orgEn": "Banka Kombëtare Tregtare (BKT)",
        "orgSq": "Banka Kombëtare Tregtare (BKT)",
        "category": "internship",
        "field": "Economics & Fintech",
        "eligibleYears": [2, 3, 4],
        "tags": ["Fintech", "AI & Data", "Startups", "Chess"],
        "city": "Tirana",
        "mode": "Hybrid",
        "payAll": 55000,
        "payLabelEn": "55,000 ALL / month",
        "payLabelSq": "55,000 ALL / muaj",
        "daysLeft": 8,
        "imageUrl": "https://images.unsplash.com/photo-1556761175-5973dc0f32e7?auto=format&fit=crop&w=900&q=80",
        "workplaceEn": "BKT Digital Innovation Floor • Tirana",
        "workplaceSq": "Kati i Inovacionit Digjital BKT • Tiranë",
        "descEn": "Help design next-generation mobile banking features and instant payment flows for young users in Albania.",
        "descSq": "Ndihmo në projektimin e veçorive të reja të mobile banking dhe pagesave të shpejta për të rinjtë në Shqipëri.",
        "bulletsEn": [
            "55,000 ALL monthly stipend with full-time job track",
            "Collaborate with product managers and data analysts",
            "Open to Computing, Economics, and Business Informatics students"
        ],
        "bulletsSq": [
            "Pagesë mujore 55,000 ALL me mundësi punësimi",
            "Bashkëpunim me menaxherë produkti dhe analistë të dhënash",
            "Hapur për studentë të Kompjuterikës, Ekonomisë dhe Informatikës"
        ]
    },
    {
        "id": "opp-5",
        "titleEn": "UI/UX Mobile App & Motion Design Intern",
        "titleSq": "Praktikant Dizajni UI/UX & Animacion Mobile",
        "orgEn": "Baboon Delivery & Tech",
        "orgSq": "Baboon Delivery & Tech",
        "category": "internship",
        "field": "Design & UX",
        "eligibleYears": [1, 2, 3, 4],
        "tags": ["UI/UX Design", "Web & App Dev", "Photography", "Music"],
        "city": "Tirana",
        "mode": "Hybrid",
        "payAll": 50000,
        "payLabelEn": "50,000 ALL / month",
        "payLabelSq": "50,000 ALL / muaj",
        "daysLeft": 14,
        "imageUrl": "https://images.unsplash.com/photo-1561070791-2526d30994b5?auto=format&fit=crop&w=900&q=80",
        "workplaceEn": "Creative Product Design Studio • Tirana",
        "workplaceSq": "Studio Kreative e Dizajnit • Tiranë",
        "descEn": "Design colorful, smooth user interfaces and micro-animations for Albania's most popular food & tech delivery app.",
        "descSq": "Dizajno ndërfaqe moderne dhe mikro-animacione për aplikacionin më të njohur të teknologjisë në Shqipëri.",
        "bulletsEn": [
            "50,000 ALL / month paid internship",
            "Learn Figma design systems & interactive prototyping",
            "Great for students who love visual art, photography & apps"
        ],
        "bulletsSq": [
            "Praktikë e paguar 50,000 ALL / muaj",
            "Mëso sisteme dizajni në Figma dhe prototipim interaktiv",
            "Ideale për studentët që pëlqejnë artin vizual dhe aplikacionet"
        ]
    },
    {
        "id": "opp-6",
        "titleEn": "Erasmus+ European Semester Exchange Grant",
        "titleSq": "Bursë Shkëmbimi Semestrale Erasmus+ në Europë",
        "orgEn": "EU Delegation & Albanian Universities",
        "orgSq": "Delegacioni i BE & Universitetet Shqiptare",
        "category": "scholarship",
        "field": "Computing and Information Technologies",
        "eligibleYears": [2, 3],
        "tags": ["Research", "AI & Data", "Cloud & Networks", "Volunteering"],
        "city": "Remote",
        "mode": "Hybrid",
        "payAll": 500000,
        "payLabelEn": "500,000 ALL Travel + Living",
        "payLabelSq": "500,000 ALL Udhëtim + Jetesa",
        "daysLeft": 16,
        "imageUrl": "https://images.unsplash.com/photo-1523050854058-8df90110c9f1?auto=format&fit=crop&w=900&q=80",
        "workplaceEn": "European Partner University Campus",
        "workplaceSq": "Kampusi Universitar Partner në Europë",
        "descEn": "Study for one full semester at a partner university in Germany, Italy, or Spain with full monthly living and flight coverage.",
        "descSq": "Studio një semestër të plotë në një universitet partner në Gjermani, Itali ose Spanjë me mbulim të plotë financiar.",
        "bulletsEn": [
            "Covers ~850 EUR/month (~85,000 ALL) + roundtrip flight",
            "Credits transfer directly to your Albanian university",
            "Open to Bachelor Year 2 & Year 3 students"
        ],
        "bulletsSq": [
            "Mbulon ~850 EUR/muaj (~85,000 ALL) + biletën e udhëtimit",
            "Kreditet njihen drejtpërdrejt në universitetin tënd",
            "Hapur për studentët e vitit të 2-të dhe të 3-të Bachelor"
        ]
    },
    {
        "id": "opp-7",
        "titleEn": "Smart Port IoT & Robotics Trainee",
        "titleSq": "Praktikant IoT & Robotikë në Portin Inteligjent",
        "orgEn": "Durrës Port Innovation Lab",
        "orgSq": "Laboratori i Inovacionit Porti i Durrësit",
        "category": "internship",
        "field": "Engineering & Robotics",
        "eligibleYears": [2, 3, 4],
        "tags": ["Robotics", "Cloud & Networks", "AI & Data", "Gaming"],
        "city": "Durrës",
        "mode": "Onsite",
        "payAll": 58000,
        "payLabelEn": "58,000 ALL / month",
        "payLabelSq": "58,000 ALL / muaj",
        "daysLeft": 9,
        "imageUrl": "https://images.unsplash.com/photo-1581092160562-40aa08e78837?auto=format&fit=crop&w=900&q=80",
        "workplaceEn": "Hardware & Robotics Lab • Durrës",
        "workplaceSq": "Laboratori Hardware & Robotikë • Durrës",
        "descEn": "Work with smart sensors, automated tracking cameras, and live logistics dashboards at Albania's largest sea port.",
        "descSq": "Puno me sensorë inteligjentë, kamera gjurmimi dhe panele logjistike në portin më të madh detar të Shqipërisë.",
        "bulletsEn": [
            "58,000 ALL / month stipend in Durrës",
            "Hands-on hardware + software telemetry projects",
            "Ideal for Engineering, Computing, and Robotics enthusiasts"
        ],
        "bulletsSq": [
            "Pagesë 58,000 ALL / muaj në Durrës",
            "Projekte praktike me sensorë dhe softuer",
            "Ideale për entuziastët e Inxhinierisë, Kompjuterikës dhe Robotikës"
        ]
    }
]


# ==============================================================================
# 3. WEIGHTED MATCHING ALGORITHM
# ==============================================================================
def score_opportunity(profile: StudentProfileRequest, opp: Dict[str, Any]) -> Dict[str, Any]:
    user_tags = set(profile.interests + profile.hobbies)
    score = 45
    reasons_en = []
    reasons_sq = []

    tech_fields = {"Computing and Information Technologies", "Computer Science & AI"}
    if opp["field"] == profile.field:
        score += 30
        reasons_en.append(f"Matches {profile.field}")
        reasons_sq.append(f"Përputhet me {profile.field}")
    elif profile.field in tech_fields and opp["field"] in tech_fields:
        score += 24
        reasons_en.append(f"Aligned with {profile.field}")
        reasons_sq.append(f"Përshtatet me {profile.field}")
    elif profile.field in tech_fields and opp["field"] in {"Economics & Fintech", "Design & UX", "Engineering & Robotics"}:
        score += 16
        reasons_en.append(f"Related to {profile.field}")
        reasons_sq.append(f"Lidhet me {profile.field}")

    shared = [t for t in opp["tags"] if t in user_tags]
    if shared:
        score += min(20, len(shared) * 7)
        reasons_en.append(f"Shared interests: {' & '.join(shared[:2])}")
        reasons_sq.append(f"Interesa të përbashkëta: {' & '.join(shared[:2])}")

    if opp["city"] == profile.city or opp["mode"] in {"Remote", "Hybrid"}:
        score += 4
        reasons_en.append(f"{opp['city']} ({opp['mode']})")
        reasons_sq.append(f"{opp['city']} ({opp['mode']})")

    return {
        **opp,
        "matchScore": min(99, score),
        "sharedTags": shared,
        "reasonsEn": reasons_en,
        "reasonsSq": reasons_sq,
    }


# ==============================================================================
# 4. REST API ENDPOINTS
# ==============================================================================
@app.get("/api/health")
def health_check():
    return {
        "status": "online",
        "app": "Hapi i parë",
        "team": "Team 8 — Kristel Shyti & Livia Hada",
        "opportunities_count": len(OPPORTUNITIES),
    }


@app.get("/api/opportunities")
def get_opportunities(category: Optional[str] = None, paid_only: bool = False):
    results = OPPORTUNITIES
    if category and category != "all":
        results = [o for o in results if o["category"] == category]
    if paid_only:
        results = [o for o in results if o["payAll"] > 0]
    return {"count": len(results), "items": results}


@app.post("/api/match")
def match_opportunities(profile: StudentProfileRequest):
    ranked = [score_opportunity(profile, opp) for opp in OPPORTUNITIES]
    ranked.sort(key=lambda x: x["matchScore"], reverse=True)
    return {"student": profile.model_dump(), "matches": ranked}


# ==============================================================================
# 5. INTERACTIVE FUTURISTIC WEB APPLICATION (SERVED AT "/")
# ==============================================================================
HTML_APP = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Hapi i parë • Smart Student Opportunity Copilot</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <script crossorigin src="https://unpkg.com/react@18/umd/react.production.min.js"></script>
  <script crossorigin src="https://unpkg.com/react-dom@18/umd/react-dom.production.min.js"></script>
  <script src="https://unpkg.com/@babel/standalone/babel.min.js"></script>
  <style>
    @keyframes popIn {
      0% { opacity: 0; transform: scale(0.9) translateY(16px); }
      70% { opacity: 1; transform: scale(1.015) translateY(-2px); }
      100% { opacity: 1; transform: scale(1) translateY(0); }
    }
    @keyframes floatSlow {
      0%, 100% { transform: translateY(0px); }
      50% { transform: translateY(-7px); }
    }
    @keyframes pulseNeon {
      0%, 100% { box-shadow: 0 0 0 0 rgba(6, 182, 212, 0.45); }
      50% { box-shadow: 0 0 0 12px rgba(6, 182, 212, 0); }
    }
    .animate-pop-in { animation: popIn 0.45s cubic-bezier(0.34, 1.56, 0.64, 1) both; }
    .animate-float { animation: floatSlow 3.2s ease-in-out infinite; }
    .animate-pulse-neon { animation: pulseNeon 2.2s infinite; }
  </style>
</head>
<body class="bg-[#F3F6FB] text-slate-900 antialiased">
  <div id="root"></div>

  <script type="text/babel">
    const { useState, useMemo, useEffect, useRef } = React;

    const TEXT = {
      en: {
        subtitle: "Smart Student Opportunity Copilot • Team 8",
        tutBadge: "QUICK GUIDE • SLIDE",
        tutSkip: "Skip to Quiz",
        tutNext: "Next →",
        tutBack: "← Back",
        tutStart: "Start 10-Second Quiz ✨",
        slides: [
          {
            emoji: "👋",
            title: "Welcome to Hapi i parë!",
            tag: "Built for Albanian Students",
            desc: "Stop scrolling messy job boards. We match you to paid internships, scholarships, and student competitions across Albania — with clear pay in ALL (Lek)."
          },
          {
            emoji: "🎯",
            title: "Tell Us What You Love",
            tag: "Studies + Interests + Hobbies",
            desc: "Answer 3 quick visual cards about your university degree, career interests, and favorite hobbies. Our FastAPI matcher scores every opportunity from 0% to 100%."
          },
          {
            emoji: "🤖",
            title: "Ask Hapi AI Anything!",
            tag: "24/7 Career Copilot",
            desc: "Need help choosing an internship, finding the highest pay in ALL, or writing an application tip? Click the glowing Hapi AI robot in the bottom-right anytime."
          }
        ],
        quizHeader: "Step-by-Step Profile Setup",
        quizSub: "Customize your profile so every recommendation fits you.",
        qName: "Your Name",
        qUni: "University",
        qYear: "Year of Study",
        qCity: "Preferred City",
        qFieldPrompt: "Choose your main field of study:",
        qInterestsPrompt: "Tap the career topics you enjoy:",
        qHobbiesPrompt: "Tap your favorite hobbies & activities:",
        qFinishBtn: "Find My Matches ✨",
        btnTutorial: "How It Works",
        btnEditProfile: "Edit Profile",
        searchPlaceholder: "Search roles, companies, skills, or cities...",
        paidOnly: "Paid in ALL Only",
        tabs: {
          all: "All Matches",
          internship: "Internships",
          scholarship: "Scholarships",
          competition: "Competitions",
          saved: "Saved"
        },
        activeProfileBar: "Matching for:",
        clearTag: "Clear filter:",
        topMatchLabel: "#1 BEST MATCH FOR YOU",
        applyBtn: "Apply / Details →",
        appliedBadge: "Applied ✓",
        daysLeft: "days left",
        whyMatched: "Why this fits you:",
        noMatches: "No opportunities match this filter right now.",
        resetFilters: "Reset Filters",
        modalWorkplace: "Workplace Preview",
        modalAbout: "About This Opportunity",
        modalPerks: "What You'll Do & Requirements",
        modalSave: "Save for Later",
        modalSaved: "Saved ♥",
        modalApplyNow: "Submit Application Now",
        modalAppliedDone: "Application Sent! 🎉",
        aiBubble: "Ask Hapi AI!",
        aiTitle: "Hapi AI Assistant",
        aiStatus: "Online • Synced with",
        aiPlaceholder: "Ask me anything in EN or SQ...",
        aiPrompts: [
          "What is my #1 best match?",
          "Show highest paying in ALL",
          "Give me an application tip",
          "Any remote opportunities?"
        ]
      },
      sq: {
        subtitle: "Asistenti Inteligjent për Studentët • Ekipi 8",
        tutBadge: "UDHËZUES I SHPEJTË • HAPI",
        tutSkip: "Kalo te Pyetësori",
        tutNext: "Vazhdo →",
        tutBack: "← Mbrapa",
        tutStart: "Fillo Pyetësorin 10-Sekondësh ✨",
        slides: [
          {
            emoji: "👋",
            title: "Mirë se erdhe në Hapi i parë!",
            tag: "Ndërtuar për Studentët në Shqipëri",
            desc: "Mos humb kohë duke kërkuar pafund. Ne të lidhim me praktika me pagesë, bursa dhe konkurse studentore në Shqipëri — me pagesa të qarta në ALL."
          },
          {
            emoji: "🎯",
            title: "Na Trego Çfarë Të Pëlqen",
            tag: "Studimet + Interesat + Hobet",
            desc: "Plotëso 3 karta të thjeshta mbi degën tënde, interesat dhe hobet. Algoritmi ynë vlerëson çdo mundësi nga 0% në 100% posaçërisht për ty."
          },
          {
            emoji: "🤖",
            title: "Pyet Hapi AI për Çdo Gjë!",
            tag: "Asistenti Yt 24/7",
            desc: "Do ndihmë për të zgjedhur praktikën më të mirë, pagesën më të lartë në ALL, apo këshilla aplikimi? Kliko robotin Hapi AI poshtë djathtas."
          }
        ],
        quizHeader: "Krijimi i Profilit Tënd",
        quizSub: "Personalizo profilin që çdo rekomandim të të përshtatet.",
        qName: "Emri Yt",
        qUni: "Universiteti",
        qYear: "Viti i Studimit",
        qCity: "Qyteti i Preferuar",
        qFieldPrompt: "Zgjidh fushën tënde kryesore të studimit:",
        qInterestsPrompt: "Kliko temat profesionale që të pëlqejnë:",
        qHobbiesPrompt: "Kliko hobet dhe aktivitetet e tua të preferuara:",
        qFinishBtn: "Zbulo Përputhjet e Mia ✨",
        btnTutorial: "Si Funksionon",
        btnEditProfile: "Ndrysho Profilin",
        searchPlaceholder: "Kërko praktika, kompani, aftësi ose qytete...",
        paidOnly: "Vetëm me Pagesë (ALL)",
        tabs: {
          all: "Të Gjitha",
          internship: "Praktika",
          scholarship: "Bursa",
          competition: "Konkurse",
          saved: "Të Ruajtura"
        },
        activeProfileBar: "Përputhjet për:",
        clearTag: "Hiq filtrin:",
        topMatchLabel: "PËRPUTHJA #1 MË E MIRË PËR TY",
        applyBtn: "Apliko / Detaje →",
        appliedBadge: "Aplikuar ✓",
        daysLeft: "ditë të mbetura",
        whyMatched: "Pse të përshtatet:",
        noMatches: "Asnjë mundësi nuk përputhet me këtë filtër.",
        resetFilters: "Rikthe Filtrat",
        modalWorkplace: "Pamja e Ambientit",
        modalAbout: "Rreth Kësaj Mundësie",
        modalPerks: "Çfarë Do të Bësh & Kërkesat",
        modalSave: "Ruaj për Më Vonë",
        modalSaved: "E Ruajtur ♥",
        modalApplyNow: "Dërgo Aplikimin Tani",
        modalAppliedDone: "Aplikimi u Dërgua! 🎉",
        aiBubble: "Pyet Hapi AI!",
        aiTitle: "Asistenti Hapi AI",
        aiStatus: "Aktiv • Sinkronizuar me",
        aiPlaceholder: "Më pyet në Shqip ose Anglisht...",
        aiPrompts: [
          "Cila është përputhja ime #1?",
          "Shfaq pagesat më të larta në ALL",
          "Më jep një këshillë aplikimi",
          "A ka mundësi Remote?"
        ]
      }
    };

    const UNIVERSITIES = [
      "AATT University",
      "Universiteti i Tiranës (FSHN)",
      "Epoka University",
      "Universiteti Polis",
      "Universiteti Mjekësor i Tiranës (UMT)",
      "Universiteti Aleksandër Moisiu Durrës"
    ];

    const STUDY_FIELDS = [
      { id: "Computing and Information Technologies", labelEn: "Computing & Information Technologies", labelSq: "Kompjuterikë & Teknologji Informacioni", emoji: "💻" },
      { id: "Computer Science & AI", labelEn: "Computer Science & AI", labelSq: "Shkenca Kompjuterike & AI", emoji: "🧠" },
      { id: "Economics & Fintech", labelEn: "Economics & Fintech", labelSq: "Ekonomi & Fintech", emoji: "💳" },
      { id: "Design & UX", labelEn: "UI/UX Design & Media", labelSq: "Dizajn UI/UX & Media", emoji: "🎨" },
      { id: "Engineering & Robotics", labelEn: "Engineering & IoT", labelSq: "Inxhinieri & IoT", emoji: "⚡" },
      { id: "Law & EU Policy", labelEn: "Law & EU Policy", labelSq: "Drejtësi & Politika BE", emoji: "🌍" }
    ];

    const INTERESTS = ["Cloud & Networks", "AI & Data", "Web & App Dev", "Cybersecurity", "Fintech", "Startups", "UI/UX Design", "Research"];
    const HOBBIES = ["Hackathons", "Gaming", "Photography", "Robotics", "Debate", "Volunteering", "Music", "Chess"];

    function App() {
      const [stage, setStage] = useState("tutorial");
      const [tutIndex, setTutIndex] = useState(0);
      const [quizStep, setQuizStep] = useState(0);
      const [lang, setLang] = useState("en");

      const [profile, setProfile] = useState({
        name: "Kristel Shyti",
        university: "AATT University",
        field: "Computing and Information Technologies",
        year: 3,
        city: "Tirana",
        interests: ["Cloud & Networks", "AI & Data", "Web & App Dev", "Cybersecurity"],
        hobbies: ["Hackathons", "Chess", "Photography"]
      });

      const [matches, setMatches] = useState([]);
      const [activeTab, setActiveTab] = useState("all");
      const [searchQuery, setSearchQuery] = useState("");
      const [paidOnly, setPaidOnly] = useState(false);
      const [tagFilter, setTagFilter] = useState(null);
      const [savedIds, setSavedIds] = useState(["opp-1", "opp-3"]);
      const [appliedIds, setAppliedIds] = useState([]);
      const [activeModalOpp, setActiveModalOpp] = useState(null);
      const [toast, setToast] = useState(null);

      const [aiOpen, setAiOpen] = useState(false);
      const [aiInput, setAiInput] = useState("");
      const [messages, setMessages] = useState([]);
      const chatEndRef = useRef(null);

      const t = TEXT[lang];

      const showToast = (msg) => {
        setToast(msg);
        setTimeout(() => setToast(null), 3000);
      };

      // Fetch live ranked matches from our FastAPI backend (/api/match)
      useEffect(() => {
        fetch("/api/match", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(profile)
        })
          .then((r) => r.json())
          .then((data) => {
            if (data && data.matches) setMatches(data.matches);
          })
          .catch((err) => console.error("API match error:", err));
      }, [profile]);

      useEffect(() => {
        setMessages([
          {
            role: "ai",
            text: lang === "en"
              ? `Hi ${profile.name}! 👋 I'm Hapi AI. I see you study ${profile.field} at ${profile.university}. Tap a question below or ask me anything!`
              : `Përshëndetje ${profile.name}! 👋 Unë jam Hapi AI. E di që studion ${profile.field} në ${profile.university}. Kliko një pyetje më poshtë!`
          }
        ]);
      }, [profile.name, profile.field, profile.university, lang]);

      useEffect(() => {
        chatEndRef.current?.scrollIntoView({ behavior: "smooth" });
      }, [messages, aiOpen]);

      const visibleOpportunities = useMemo(() => {
        return matches.filter((opp) => {
          if (activeTab === "saved" && !savedIds.includes(opp.id) && !appliedIds.includes(opp.id)) return false;
          if (activeTab !== "all" && activeTab !== "saved" && opp.category !== activeTab) return false;
          if (paidOnly && opp.payAll <= 0) return false;
          if (tagFilter && !opp.tags.includes(tagFilter)) return false;
          if (searchQuery.trim()) {
            const q = searchQuery.toLowerCase();
            const hit =
              opp.titleEn.toLowerCase().includes(q) ||
              opp.titleSq.toLowerCase().includes(q) ||
              opp.orgEn.toLowerCase().includes(q) ||
              opp.city.toLowerCase().includes(q) ||
              opp.tags.some((tg) => tg.toLowerCase().includes(q));
            if (!hit) return false;
          }
          return true;
        });
      }, [matches, activeTab, savedIds, appliedIds, paidOnly, tagFilter, searchQuery]);

      const topMatch = visibleOpportunities[0] || matches[0];
      const gridCards = visibleOpportunities.length > 1 ? visibleOpportunities.slice(1) : visibleOpportunities;

      const toggleSave = (id, e) => {
        if (e) e.stopPropagation();
        const exists = savedIds.includes(id);
        setSavedIds((prev) => (exists ? prev.filter((x) => x !== id) : [...prev, id]));
        showToast(exists ? (lang === "en" ? "Removed from Saved" : "U hoq nga të ruajturat") : (lang === "en" ? "Saved to your list! ♥" : "U ruajt në listë! ♥"));
      };

      const applyToOpp = (opp, e) => {
        if (e) e.stopPropagation();
        if (!appliedIds.includes(opp.id)) setAppliedIds((prev) => [...prev, opp.id]);
        showToast(lang === "en" ? `🎉 Application sent to ${opp.orgEn}!` : `🎉 Aplikimi u dërgua te ${opp.orgSq}!`);
      };

      const askHapiAI = (customText) => {
        const promptText = (customText || aiInput).trim();
        if (!promptText || matches.length === 0) return;
        setMessages((prev) => [...prev, { role: "user", text: promptText }]);
        setAiInput("");

        const q = promptText.toLowerCase();
        const best = matches[0];
        const highestPaid = [...matches].sort((a, b) => b.payAll - a.payAll)[0];
        const remoteList = matches.filter((o) => o.mode === "Remote" || o.mode === "Hybrid");

        let reply = "";
        if (q.includes("pay") || q.includes("all") || q.includes("pages") || q.includes("highest") || q.includes("lart")) {
          setPaidOnly(true);
          reply = lang === "en"
            ? `💰 The highest-paying opportunity is "${highestPaid.titleEn}" by ${highestPaid.orgEn} offering ${highestPaid.payLabelEn}! I turned on the "Paid in ALL Only" filter for you.`
            : `💰 Mundësia me pagesën më të lartë është "${highestPaid.titleSq}" nga ${highestPaid.orgSq} me ${highestPaid.payLabelSq}!`;
        } else if (q.includes("remote") || q.includes("online") || q.includes("shtëpi")) {
          reply = lang === "en"
            ? `🌍 You have ${remoteList.length} Remote/Hybrid matches! Top pick: ${remoteList[0].titleEn} (${remoteList[0].payLabelEn}).`
            : `🌍 Ke ${remoteList.length} mundësi Remote/Hibrid! Zgjedhja kryesore: ${remoteList[0].titleSq} (${remoteList[0].payLabelSq}).`;
        } else if (q.includes("tip") || q.includes("këshill") || q.includes("apply")) {
          reply = lang === "en"
            ? `🚀 Tip for ${profile.name}: Highlight your ${profile.field} studies at ${profile.university} and your ${profile.interests.slice(0, 2).join(" & ")} skills when applying to ${best.orgEn}!`
            : `🚀 Këshillë për ${profile.name}: Përmend studimet në ${profile.field} te ${profile.university} dhe aftësitë në ${profile.interests.slice(0, 2).join(" & ")}!`;
        } else {
          reply = lang === "en"
            ? `✨ Your #1 match is "${best.titleEn}" at ${best.orgEn} (${best.matchScore}% Match • ${best.payLabelEn})!`
            : `✨ Përputhja jote #1 është "${best.titleSq}" te ${best.orgSq} (${best.matchScore}% Përputhje • ${best.payLabelSq})!`;
        }

        setTimeout(() => {
          setMessages((prev) => [...prev, { role: "ai", text: reply }]);
        }, 250);
      };

      // STAGE 1: TUTORIAL
      if (stage === "tutorial") {
        const slide = t.slides[tutIndex];
        return (
          <div className="min-h-screen bg-gradient-to-br from-[#EEF2FF] via-[#F8FAFC] to-[#ECFEFF] flex flex-col justify-between p-4 sm:p-8">
            <header className="max-w-3xl w-full mx-auto flex items-center justify-between">
              <div className="font-extrabold text-xl text-slate-900">✨ Hapi i parë<span className="text-cyan-500">.</span></div>
              <div className="flex items-center gap-3">
                <div className="flex bg-white border border-slate-200 rounded-full p-1">
                  <button onClick={() => setLang("sq")} className={`px-3 py-1 rounded-full text-xs font-bold ${lang === "sq" ? "bg-slate-900 text-cyan-400" : "text-slate-500"}`}>SQ</button>
                  <button onClick={() => setLang("en")} className={`px-3 py-1 rounded-full text-xs font-bold ${lang === "en" ? "bg-slate-900 text-cyan-400" : "text-slate-500"}`}>EN</button>
                </div>
                <button onClick={() => setStage("quiz")} className="text-xs font-bold text-indigo-600 underline">{t.tutSkip}</button>
              </div>
            </header>

            <main className="max-w-2xl w-full mx-auto my-auto py-6">
              <div key={`${tutIndex}-${lang}`} className="animate-pop-in bg-white rounded-[32px] p-8 sm:p-10 shadow-xl border border-white text-center">
                <span className="inline-block px-3.5 py-1 rounded-full bg-indigo-50 text-indigo-600 font-mono text-xs font-bold mb-5">
                  {t.tutBadge} {tutIndex + 1} / 3
                </span>
                <div className="w-20 h-20 mx-auto mb-5 rounded-3xl bg-gradient-to-tr from-cyan-400/20 to-indigo-500/20 flex items-center justify-center text-4xl animate-float">
                  {slide.emoji}
                </div>
                <div className="text-xs font-bold uppercase tracking-wider text-cyan-600 mb-1">{slide.tag}</div>
                <h1 className="text-2xl sm:text-3xl font-extrabold text-slate-900 mb-3">{slide.title}</h1>
                <p className="text-slate-600 text-sm sm:text-base max-w-lg mx-auto mb-8">{slide.desc}</p>

                <div className="flex items-center justify-between pt-4 border-t border-slate-100">
                  <button onClick={() => setTutIndex((i) => Math.max(0, i - 1))} disabled={tutIndex === 0} className={`px-4 py-2.5 rounded-2xl text-xs font-bold ${tutIndex === 0 ? "opacity-30" : "bg-slate-100 hover:bg-slate-200"}`}>{t.tutBack}</button>
                  <div className="flex gap-2">
                    {[0, 1, 2].map((d) => (
                      <button key={d} onClick={() => setTutIndex(d)} className={`h-2.5 rounded-full transition-all ${tutIndex === d ? "w-8 bg-indigo-600" : "w-2.5 bg-slate-300"}`} />
                    ))}
                  </div>
                  {tutIndex < 2 ? (
                    <button onClick={() => setTutIndex((i) => i + 1)} className="px-6 py-3 rounded-2xl bg-slate-900 hover:bg-indigo-600 text-white text-xs font-bold shadow-lg">{t.tutNext}</button>
                  ) : (
                    <button onClick={() => setStage("quiz")} className="px-6 py-3 rounded-2xl bg-gradient-to-r from-cyan-500 via-indigo-600 to-fuchsia-600 text-white text-xs font-bold shadow-lg">{t.tutStart}</button>
                  )}
                </div>
              </div>
            </main>
            <footer className="text-center text-xs text-slate-400">Team 8 • Kristel Shyti & Livia Hada • Hapi i parë</footer>
          </div>
        );
      }

      // STAGE 2: QUESTIONNAIRE
      if (stage === "quiz") {
        const toggleItem = (key, val) => {
          setProfile((prev) => ({
            ...prev,
            [key]: prev[key].includes(val) ? prev[key].filter((x) => x !== val) : [...prev[key], val]
          }));
        };

        return (
          <div className="min-h-screen bg-gradient-to-br from-[#EEF2FF] via-[#F8FAFC] to-[#ECFEFF] flex flex-col justify-between p-4 sm:p-8">
            <header className="max-w-3xl w-full mx-auto flex items-center justify-between">
              <div className="font-extrabold text-lg text-slate-900">✨ Hapi i parë<span className="text-cyan-500">.</span></div>
              <div className="flex items-center gap-2">
                <button onClick={() => { setTutIndex(0); setStage("tutorial"); }} className="px-3 py-1.5 rounded-full bg-white border text-xs font-semibold text-slate-600">{t.btnTutorial}</button>
                <div className="flex bg-white border rounded-full p-1">
                  <button onClick={() => setLang("sq")} className={`px-2.5 py-0.5 rounded-full text-xs font-bold ${lang === "sq" ? "bg-slate-900 text-cyan-400" : "text-slate-500"}`}>SQ</button>
                  <button onClick={() => setLang("en")} className={`px-2.5 py-0.5 rounded-full text-xs font-bold ${lang === "en" ? "bg-slate-900 text-cyan-400" : "text-slate-500"}`}>EN</button>
                </div>
              </div>
            </header>

            <main className="max-w-3xl w-full mx-auto my-auto py-6">
              <div key={quizStep} className="animate-pop-in bg-white rounded-[32px] p-6 sm:p-9 shadow-xl border border-white">
                <h2 className="text-2xl font-extrabold text-slate-900">{t.quizHeader}</h2>
                <p className="text-sm text-slate-500 mb-6">{t.quizSub}</p>

                {quizStep === 0 && (
                  <div className="space-y-4">
                    <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
                      <div>
                        <label className="block text-xs font-bold text-slate-500 mb-1">{t.qName}</label>
                        <input value={profile.name} onChange={(e) => setProfile({ ...profile, name: e.target.value })} className="w-full px-3.5 py-2.5 rounded-xl bg-slate-50 border text-sm font-semibold" />
                      </div>
                      <div>
                        <label className="block text-xs font-bold text-slate-500 mb-1">{t.qUni}</label>
                        <select value={profile.university} onChange={(e) => setProfile({ ...profile, university: e.target.value })} className="w-full px-3.5 py-2.5 rounded-xl bg-slate-50 border text-sm font-semibold">
                          {UNIVERSITIES.map((u) => <option key={u} value={u}>{u}</option>)}
                        </select>
                      </div>
                    </div>
                    <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
                      <div>
                        <label className="block text-xs font-bold text-slate-500 mb-1">{t.qCity}</label>
                        <select value={profile.city} onChange={(e) => setProfile({ ...profile, city: e.target.value })} className="w-full px-3.5 py-2.5 rounded-xl bg-slate-50 border text-sm font-semibold">
                          {["Tirana", "Durrës", "Vlorë", "Shkodër", "Remote"].map((c) => <option key={c} value={c}>{c}</option>)}
                        </select>
                      </div>
                      <div>
                        <label className="block text-xs font-bold text-slate-500 mb-1">{t.qYear}</label>
                        <div className="grid grid-cols-4 gap-1.5">
                          {[1, 2, 3, 4].map((yr) => (
                            <button key={yr} type="button" onClick={() => setProfile({ ...profile, year: yr })} className={`py-2.5 rounded-xl font-mono text-xs font-bold border ${profile.year === yr ? "bg-indigo-600 text-white" : "bg-slate-50 text-slate-600"}`}>Y{yr}</button>
                          ))}
                        </div>
                      </div>
                    </div>
                    <div>
                      <label className="block text-xs font-bold text-slate-500 mb-2">{t.qFieldPrompt}</label>
                      <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
                        {STUDY_FIELDS.map((f) => (
                          <button key={f.id} type="button" onClick={() => setProfile({ ...profile, field: f.id })} className={`p-3.5 rounded-2xl border text-left flex items-center gap-3 ${profile.field === f.id ? "bg-slate-900 text-white shadow-lg" : "bg-slate-50 text-slate-700"}`}>
                            <span className="text-xl">{f.emoji}</span>
                            <span className="text-xs sm:text-sm font-bold">{lang === "en" ? f.labelEn : f.labelSq}</span>
                          </button>
                        ))}
                      </div>
                    </div>
                  </div>
                )}

                {quizStep === 1 && (
                  <div>
                    <p className="text-sm font-semibold text-slate-700 mb-4">{t.qInterestsPrompt}</p>
                    <div className="grid grid-cols-2 sm:grid-cols-4 gap-3">
                      {INTERESTS.map((item) => (
                        <button key={item} type="button" onClick={() => toggleItem("interests", item)} className={`p-4 rounded-2xl border text-xs font-bold transition ${profile.interests.includes(item) ? "bg-gradient-to-tr from-cyan-500 to-indigo-600 text-white shadow-lg scale-105" : "bg-slate-50 text-slate-700"}`}>
                          {item}
                        </button>
                      ))}
                    </div>
                  </div>
                )}

                {quizStep === 2 && (
                  <div>
                    <p className="text-sm font-semibold text-slate-700 mb-4">{t.qHobbiesPrompt}</p>
                    <div className="grid grid-cols-2 sm:grid-cols-4 gap-3">
                      {HOBBIES.map((item) => (
                        <button key={item} type="button" onClick={() => toggleItem("hobbies", item)} className={`p-4 rounded-2xl border text-xs font-bold transition ${profile.hobbies.includes(item) ? "bg-gradient-to-tr from-fuchsia-500 to-indigo-600 text-white shadow-lg scale-105" : "bg-slate-50 text-slate-700"}`}>
                          {item}
                        </button>
                      ))}
                    </div>
                  </div>
                )}

                <div className="flex items-center justify-between mt-8 pt-4 border-t border-slate-100">
                  <button type="button" onClick={() => setQuizStep((s) => Math.max(0, s - 1))} disabled={quizStep === 0} className={`px-4 py-2.5 rounded-2xl text-xs font-bold ${quizStep === 0 ? "opacity-30" : "bg-slate-100"}`}>{t.tutBack}</button>
                  {quizStep < 2 ? (
                    <button type="button" onClick={() => setQuizStep((s) => s + 1)} className="px-6 py-3 rounded-2xl bg-slate-900 text-white text-xs font-bold">{t.tutNext}</button>
                  ) : (
                    <button type="button" onClick={() => { setStage("dashboard"); showToast(`✨ Matches ready for ${profile.name}!`); }} className="px-7 py-3 rounded-2xl bg-gradient-to-r from-cyan-500 via-indigo-600 to-fuchsia-600 text-white text-xs sm:text-sm font-extrabold shadow-xl">{t.qFinishBtn}</button>
                  )}
                </div>
              </div>
            </main>
          </div>
        );
      }

      // STAGE 3: DASHBOARD
      return (
        <div className="min-h-screen bg-[#F3F6FB] pb-24">
          {toast && (
            <div className="fixed top-5 right-5 z-50 animate-pop-in bg-slate-900 text-cyan-300 border border-cyan-400/40 px-4 py-3 rounded-2xl shadow-2xl text-xs font-bold">
              {toast}
            </div>
          )}

          <header className="sticky top-0 z-30 bg-white/90 backdrop-blur-xl border-b border-slate-200 px-4 sm:px-8 py-3.5">
            <div className="max-w-6xl mx-auto flex flex-wrap items-center justify-between gap-3">
              <div>
                <div className="font-extrabold text-base text-slate-900">✨ Hapi i parë<span className="text-cyan-500">.</span></div>
                <div className="text-[10px] text-slate-500 hidden sm:block">{t.subtitle}</div>
              </div>

              <div className="flex flex-wrap items-center gap-2">
                <button onClick={() => { setTutIndex(0); setStage("tutorial"); }} className="px-3 py-1.5 rounded-full bg-indigo-50 text-indigo-700 text-xs font-bold">{t.btnTutorial}</button>
                <button onClick={() => { setQuizStep(0); setStage("quiz"); }} className="px-3 py-1.5 rounded-full bg-slate-100 text-slate-800 text-xs font-bold">{t.btnEditProfile}</button>
                <div className="flex bg-slate-100 rounded-full p-0.5 border">
                  <button onClick={() => setLang("sq")} className={`px-2.5 py-1 rounded-full text-[11px] font-bold ${lang === "sq" ? "bg-slate-900 text-cyan-400" : "text-slate-500"}`}>SQ</button>
                  <button onClick={() => setLang("en")} className={`px-2.5 py-1 rounded-full text-[11px] font-bold ${lang === "en" ? "bg-slate-900 text-cyan-400" : "text-slate-500"}`}>EN</button>
                </div>
                <div className="px-3 py-1.5 rounded-full bg-slate-900 text-cyan-300 text-xs font-bold">{profile.name}</div>
              </div>
            </div>
          </header>

          <main className="max-w-6xl mx-auto px-4 sm:px-8 pt-6 space-y-6">
            {/* Profile Bar */}
            <section className="animate-pop-in bg-white rounded-3xl p-4 sm:p-5 border border-slate-200 shadow-sm flex flex-wrap items-center justify-between gap-3">
              <div className="flex flex-wrap items-center gap-2">
                <span className="text-xs font-bold text-slate-500">{t.activeProfileBar}</span>
                <span className="px-3 py-1 rounded-full bg-slate-900 text-cyan-300 text-xs font-bold">
                  {profile.name} • {profile.university} • {profile.field} (Y{profile.year})
                </span>
                {[...profile.interests, ...profile.hobbies].map((tag) => (
                  <button key={tag} onClick={() => setTagFilter(tagFilter === tag ? null : tag)} className={`px-3 py-1 rounded-full text-xs font-semibold border transition ${tagFilter === tag ? "bg-indigo-600 text-white" : "bg-indigo-50 text-indigo-700 border-indigo-100"}`}>
                    {tag}
                  </button>
                ))}
              </div>
              {tagFilter && (
                <button onClick={() => setTagFilter(null)} className="text-xs font-bold text-rose-600 underline">{t.clearTag} {tagFilter}</button>
              )}
            </section>

            {/* Filters */}
            <section className="flex flex-wrap items-center justify-between gap-3">
              <div className="flex flex-wrap gap-1.5 bg-white p-1.5 rounded-2xl border border-slate-200 shadow-sm">
                {[
                  { id: "all", label: t.tabs.all },
                  { id: "internship", label: t.tabs.internship },
                  { id: "scholarship", label: t.tabs.scholarship },
                  { id: "competition", label: t.tabs.competition },
                  { id: "saved", label: `${t.tabs.saved} (${savedIds.length + appliedIds.length})` }
                ].map((tab) => (
                  <button key={tab.id} onClick={() => setActiveTab(tab.id)} className={`px-3.5 py-2 rounded-xl text-xs font-bold ${activeTab === tab.id ? "bg-slate-900 text-white" : "text-slate-600 hover:bg-slate-100"}`}>
                    {tab.label}
                  </button>
                ))}
              </div>

              <div className="flex flex-wrap items-center gap-2">
                <input value={searchQuery} onChange={(e) => setSearchQuery(e.target.value)} placeholder={t.searchPlaceholder} className="px-4 py-2.5 rounded-2xl bg-white border border-slate-200 text-xs font-medium w-60" />
                <button onClick={() => setPaidOnly(!paidOnly)} className={`px-3.5 py-2.5 rounded-2xl text-xs font-bold border ${paidOnly ? "bg-emerald-500 text-white" : "bg-white text-slate-700"}`}>
                  {t.paidOnly}
                </button>
              </div>
            </section>

            {/* #1 Top Match Spotlight */}
            {topMatch && visibleOpportunities.length > 0 && (
              <section onClick={() => setActiveModalOpp(topMatch)} className="animate-pop-in bg-white rounded-[32px] border border-slate-200 overflow-hidden shadow-md hover:shadow-xl transition cursor-pointer grid grid-cols-1 lg:grid-cols-12">
                <div className="lg:col-span-7 p-6 sm:p-8 flex flex-col justify-between">
                  <div>
                    <div className="flex flex-wrap items-center gap-2 mb-3">
                      <span className="px-3 py-1 rounded-full bg-gradient-to-r from-cyan-500 to-indigo-600 text-white text-[11px] font-extrabold">⚡ {t.topMatchLabel} • {topMatch.matchScore}%</span>
                      <span className="px-2.5 py-1 rounded-full bg-slate-100 text-slate-700 text-[11px] font-bold capitalize">{topMatch.category}</span>
                      <span className="text-xs font-semibold text-slate-500">📍 {topMatch.city} • {topMatch.mode}</span>
                    </div>
                    <h2 className="text-xl sm:text-2xl font-extrabold text-slate-900 mb-1">{lang === "en" ? topMatch.titleEn : topMatch.titleSq}</h2>
                    <div className="text-sm font-bold text-indigo-600 mb-3">{lang === "en" ? topMatch.orgEn : topMatch.orgSq}</div>
                    <p className="text-sm text-slate-600 mb-4">{lang === "en" ? topMatch.descEn : topMatch.descSq}</p>
                    <div className="flex flex-wrap items-center gap-2 mb-5">
                      <span className="text-xs font-bold text-slate-500">{t.whyMatched}</span>
                      {(lang === "en" ? topMatch.reasonsEn : topMatch.reasonsSq).map((r) => (
                        <span key={r} className="px-2.5 py-1 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-700 text-[11px] font-bold">✓ {r}</span>
                      ))}
                    </div>
                  </div>
                  <div className="flex items-center justify-between pt-4 border-t border-slate-100">
                    <div>
                      <div className="font-mono text-lg font-extrabold text-emerald-600">{lang === "en" ? topMatch.payLabelEn : topMatch.payLabelSq}</div>
                      <div className="text-xs text-slate-400">⏳ {topMatch.daysLeft} {t.daysLeft}</div>
                    </div>
                    <div className="flex items-center gap-2">
                      <button onClick={(e) => toggleSave(topMatch.id, e)} className="px-3.5 py-2.5 rounded-2xl border bg-slate-50 text-xs font-bold">{savedIds.includes(topMatch.id) ? "♥" : "♡"}</button>
                      <button onClick={(e) => { e.stopPropagation(); setActiveModalOpp(topMatch); }} className="px-5 py-3 rounded-2xl bg-slate-900 hover:bg-indigo-600 text-white text-xs font-extrabold">{appliedIds.includes(topMatch.id) ? t.appliedBadge : t.applyBtn}</button>
                    </div>
                  </div>
                </div>
                <div className="lg:col-span-5 relative min-h-[240px] bg-slate-900">
                  <img src={topMatch.imageUrl} alt={topMatch.titleEn} className="w-full h-full object-cover" />
                  <div className="absolute inset-0 bg-gradient-to-t from-slate-950/80 via-transparent to-transparent" />
                  <span className="absolute top-3 left-3 px-3 py-1 rounded-full bg-slate-950/80 text-cyan-300 text-[10px] font-bold">📷 {lang === "en" ? topMatch.workplaceEn : topMatch.workplaceSq}</span>
                  <span className="absolute top-3 right-3 px-3 py-1.5 rounded-full bg-slate-950/90 text-cyan-400 font-mono text-xs font-extrabold border border-cyan-400/40">{topMatch.matchScore}%</span>
                </div>
              </section>
            )}

            {/* Grid Cards */}
            <section className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
              {gridCards.map((opp, idx) => (
                <article key={opp.id} onClick={() => setActiveModalOpp(opp)} style={{ animationDelay: `${idx * 60}ms` }} className="animate-pop-in bg-white rounded-[28px] border border-slate-200 overflow-hidden flex flex-col justify-between shadow-sm hover:shadow-xl hover:-translate-y-1 transition cursor-pointer">
                  <div>
                    <div className="relative h-40 bg-slate-900">
                      <img src={opp.imageUrl} alt={opp.titleEn} className="w-full h-full object-cover" />
                      <div className="absolute inset-0 bg-gradient-to-t from-slate-950/80 via-transparent to-transparent" />
                      <span className="absolute top-2.5 left-2.5 max-w-[72%] truncate px-2.5 py-1 rounded-full bg-slate-950/80 text-cyan-300 text-[10px] font-bold">📷 {lang === "en" ? opp.workplaceEn : opp.workplaceSq}</span>
                      <span className="absolute top-2.5 right-2.5 px-2.5 py-1 rounded-full bg-slate-950/90 text-cyan-400 font-mono text-[11px] font-bold border border-cyan-400/30">{opp.matchScore}%</span>
                      <div className="absolute bottom-2.5 left-3 right-3 flex items-center justify-between">
                        <div className="flex gap-1.5">
                          {opp.tags.slice(0, 2).map((tg) => (
                            <button key={tg} onClick={(e) => { e.stopPropagation(); setTagFilter(tagFilter === tg ? null : tg); }} className="px-2 py-0.5 rounded-md bg-white/95 text-slate-900 text-[10px] font-bold">{tg}</button>
                          ))}
                        </div>
                        <span className="px-2 py-0.5 rounded bg-slate-950/80 text-white text-[9px] font-bold uppercase">{opp.category}</span>
                      </div>
                    </div>
                    <div className="p-5">
                      <div className="text-xs font-bold text-indigo-600 mb-1 truncate">{lang === "en" ? opp.orgEn : opp.orgSq}</div>
                      <h3 className="font-extrabold text-base text-slate-900 mb-2 line-clamp-2">{lang === "en" ? opp.titleEn : opp.titleSq}</h3>
                      <p className="text-xs text-slate-500 line-clamp-2">{lang === "en" ? opp.descEn : opp.descSq}</p>
                    </div>
                  </div>
                  <div className="px-5 py-3.5 bg-slate-50 border-t border-slate-100 flex items-center justify-between">
                    <div>
                      <div className="font-mono text-xs font-extrabold text-emerald-600">{lang === "en" ? opp.payLabelEn : opp.payLabelSq}</div>
                      <div className="text-[11px] text-slate-400">{opp.city} • {opp.daysLeft} {t.daysLeft}</div>
                    </div>
                    <div className="flex items-center gap-1.5">
                      <button onClick={(e) => toggleSave(opp.id, e)} className="px-2.5 py-1.5 rounded-xl border bg-white text-xs font-bold">{savedIds.includes(opp.id) ? "♥" : "♡"}</button>
                      <button onClick={(e) => { e.stopPropagation(); setActiveModalOpp(opp); }} className="px-3 py-2 rounded-xl bg-slate-900 text-white text-[11px] font-extrabold">{appliedIds.includes(opp.id) ? t.appliedBadge : t.applyBtn}</button>
                    </div>
                  </div>
                </article>
              ))}
            </section>
          </main>

          {/* Modal */}
          {activeModalOpp && (
            <div onClick={() => setActiveModalOpp(null)} className="fixed inset-0 z-50 bg-slate-950/60 backdrop-blur-sm flex items-center justify-center p-4">
              <div onClick={(e) => e.stopPropagation()} className="animate-pop-in bg-white rounded-[32px] max-w-xl w-full overflow-hidden shadow-2xl max-h-[90vh] overflow-y-auto">
                <div className="relative h-56 bg-slate-900">
                  <img src={activeModalOpp.imageUrl} alt={activeModalOpp.titleEn} className="w-full h-full object-cover" />
                  <div className="absolute inset-0 bg-gradient-to-t from-slate-950/90 via-slate-950/30 to-transparent" />
                  <button onClick={() => setActiveModalOpp(null)} className="absolute top-4 right-4 px-3 py-1.5 rounded-full bg-slate-950/80 text-white text-xs font-bold">✕</button>
                  <div className="absolute bottom-4 left-6 right-6">
                    <span className="px-2.5 py-1 rounded-full bg-cyan-400 text-slate-950 text-[10px] font-extrabold uppercase">{activeModalOpp.category} • {activeModalOpp.city}</span>
                    <h2 className="text-xl font-extrabold text-white mt-1.5">{lang === "en" ? activeModalOpp.titleEn : activeModalOpp.titleSq}</h2>
                  </div>
                </div>
                <div className="p-6 space-y-4">
                  <div className="flex justify-between items-center pb-3 border-b">
                    <span className="text-sm font-bold text-indigo-600">{lang === "en" ? activeModalOpp.orgEn : activeModalOpp.orgSq}</span>
                    <span className="font-mono text-sm font-extrabold text-emerald-600">{lang === "en" ? activeModalOpp.payLabelEn : activeModalOpp.payLabelSq}</span>
                  </div>
                  <p className="text-sm text-slate-600">{lang === "en" ? activeModalOpp.descEn : activeModalOpp.descSq}</p>
                  <div className="p-4 rounded-2xl bg-slate-50 space-y-2">
                    <div className="text-xs font-extrabold uppercase text-slate-500">{t.modalPerks}</div>
                    {(lang === "en" ? activeModalOpp.bulletsEn : activeModalOpp.bulletsSq).map((b, i) => (
                      <div key={i} className="text-xs text-slate-700 font-medium">✓ {b}</div>
                    ))}
                  </div>
                  <div className="flex justify-end gap-2 pt-2">
                    <button onClick={(e) => toggleSave(activeModalOpp.id, e)} className="px-4 py-3 rounded-2xl bg-slate-100 text-xs font-bold">{savedIds.includes(activeModalOpp.id) ? t.modalSaved : t.modalSave}</button>
                    <button onClick={(e) => applyToOpp(activeModalOpp, e)} className="px-6 py-3 rounded-2xl bg-gradient-to-r from-cyan-500 via-indigo-600 to-fuchsia-600 text-white text-xs font-extrabold">
                      {appliedIds.includes(activeModalOpp.id) ? t.modalAppliedDone : t.modalApplyNow}
                    </button>
                  </div>
                </div>
              </div>
            </div>
          )}

          {/* Hapi AI Helper */}
          <div className="fixed bottom-5 right-5 z-40">
            {aiOpen ? (
              <div className="animate-pop-in w-[340px] sm:w-[380px] bg-white rounded-[28px] border border-slate-200 shadow-2xl overflow-hidden flex flex-col">
                <div className="p-4 bg-slate-900 text-white flex items-center justify-between">
                  <div>
                    <div className="font-extrabold text-xs">🤖 {t.aiTitle}</div>
                    <div className="text-[10px] text-cyan-400">● {t.aiStatus} {profile.name}</div>
                  </div>
                  <button onClick={() => setAiOpen(false)} className="px-2.5 py-1 rounded-lg bg-white/10 text-xs font-bold">✕</button>
                </div>
                <div className="p-4 h-60 overflow-y-auto space-y-3 bg-slate-50 text-xs">
                  {messages.map((m, i) => (
                    <div key={i} className={`flex ${m.role === "user" ? "justify-end" : "justify-start"}`}>
                      <div className={`max-w-[85%] px-3.5 py-2.5 rounded-2xl whitespace-pre-line ${m.role === "user" ? "bg-indigo-600 text-white font-semibold" : "bg-white text-slate-800 border"}`}>{m.text}</div>
                    </div>
                  ))}
                  <div ref={chatEndRef} />
                </div>
                <div className="px-3 py-2 bg-white border-t flex gap-1.5 overflow-x-auto">
                  {t.aiPrompts.map((chip) => (
                    <button key={chip} onClick={() => askHapiAI(chip)} className="px-2.5 py-1 rounded-full bg-indigo-50 text-indigo-700 text-[10px] font-bold whitespace-nowrap">{chip}</button>
                  ))}
                </div>
                <form onSubmit={(e) => { e.preventDefault(); askHapiAI(); }} className="p-3 bg-white border-t flex gap-2">
                  <input value={aiInput} onChange={(e) => setAiInput(e.target.value)} placeholder={t.aiPlaceholder} className="flex-1 px-3.5 py-2 rounded-xl bg-slate-100 text-xs" />
                  <button type="submit" className="px-4 py-2 rounded-xl bg-slate-900 text-cyan-400 text-xs font-bold">Send</button>
                </form>
              </div>
            ) : (
              <button onClick={() => setAiOpen(true)} className="animate-pulse-neon px-5 py-3.5 rounded-full bg-slate-900 hover:bg-indigo-600 text-white font-extrabold text-xs shadow-2xl transition">
                🤖 {t.aiBubble}
              </button>
            )}
          </div>
        </div>
      );
    }

    const root = ReactDOM.createRoot(document.getElementById("root"));
    root.render(<App />);
  </script>
</body>
</html>
"""


@app.get("/", response_class=HTMLResponse)
def serve_web_app():
    """Serves the complete interactive Hapi i parë web application at the root URL."""
    return HTMLResponse(content=HTML_APP)


# ==============================================================================
# 6. LOCAL / CLOUD ENTRYPOINT
# ==============================================================================
if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)