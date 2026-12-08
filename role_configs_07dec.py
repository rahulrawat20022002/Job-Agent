"""Role configuration for a manual request on 7 December 2026.

Rah asked directly in chat for a CV for Picnic's Analytics Future Leaders
Graduate Program in Duesseldorf (Greenhouse job id 7185834). This is a
live request from Rah, not a scheduled run, so it bypasses the backlog
gate. The role is an analytics graduate programme, outside the 26 August
2026 AI Engineer / AI Evaluation search narrowing; drafted because Rah
asked for it explicitly.

Posting language: English -> EN track (20 July 2026 rule). Posting asks
for a quantitative Masters, Python, SQL, Excel, PowerPoint, entrepreneurial
ownership, fluent English, German a plus. Domains: Consumer (pricing,
supplier analysis), Logistics (demand forecasting, route optimisation),
Other (scalable systems). Excel and PowerPoint are not evidenced in any
project bullet so they are not claimed on the CV.

Prior history: Picnic "Working Student, Business Analyst Logistic
Analytics" is logged in Notion as rejected; this is a different role.
"""

from role_configs import (
    ERAY_BULLETS_EN,
    DIABETES_BULLETS_EN,
    CERT_GOOGLE,
    CERT_SAS,
    CERT_AWS,
    ACH_USAII_EN,
    P_FLIGHT_EN,
    P_CREDITIQ_EN,
)


CONFIGS_07DEC = [
    # Picnic, Duesseldorf
    # Analytics, Future Leaders Graduate Program
    # Apply: https://jobs.picnic.app/nl/vacancies?gh_jid=7185834
    {
        "folder": "Picnic Duesseldorf Analytics Future Leaders Graduate Program",
        "company": "Picnic",
        "lang": "en",
        "location": "Duesseldorf",
        "apply_link": "https://jobs.picnic.app/nl/vacancies?gh_jid=7185834&gh_src=968766c31us",
        "apply_method": "company-portal",
        "source": "Company Page",
        "german_level": "B1",
        "tag": "Data Science Master's Student | Forecasting, Analytics Pipelines and Decision Tools | Python + SQL + BigQuery",
        "role_strip": "Analytics, Future Leaders Graduate Program",
        "cl_date": "7 December 2026",
        "cl_subject": "Analytics, Future Leaders Graduate Program in Duesseldorf",
        "profile": "Master's student in Data Science and Analytics at SRH Heidelberg, GPA 1.9, who builds the solution end to end instead of stopping at the slide. I currently work at Picnic as a Shopper, so I know your order flow from the hub floor. At eRay GmbH I owned a lake water quality forecast, traced false predictions to their root cause and reached R squared 0.86. I have also built a cloud pipeline in Python, SQL, BigQuery, dbt and Airflow over 128 thousand records that refreshes itself every 15 minutes.",
        # Current job, added 8 Dec 2026 at Rah's live instruction; Rah gave
        # the start date 1 December 2025, still employed. Hub city not given.
        "current_experience": {
            "company": "Picnic",
            "title": "Shopper",
            "dates": "Dec 2025 to Present",
            "place": "",
            "bullets": [
                "Manage the order flow in the Picnic hub, picking customer items from the shelves into the picking cart.",
                "Check the quality of every item and handle it safely before it goes into a customer order.",
                "Raise stock alerts and slot shelves so items stay in the right place and ready for the next picks.",
            ],
            "stack": [],
        },
                "ss_collapse": True,
        # 8 Dec 2026, Rah: one short line each, kept together on one page.
        # Facts from master-projects.md project 10.
        "ss_ft_short": [
            "Built React components for internal dashboards and employee portals and moved about 8 client screens from AngularJS to React with no production incidents.",
        ],
        "ss_intern_short": [
            "Shipped charts, filters and profile pages under senior code review and wrote tests for my own code.",
        ],
        "experience_bullets": ERAY_BULLETS_EN,
        "projects": [P_FLIGHT_EN, P_CREDITIQ_EN],
        "research_bullets": DIABETES_BULLETS_EN,
        "certifications": [CERT_GOOGLE, CERT_SAS, CERT_AWS],
        "achievements": [ACH_USAII_EN],
        "cl_paragraphs": [
            "I am writing to apply for the Analytics, Future Leaders Graduate Program at Picnic in Duesseldorf. I am completing my Master's in Data Science and Analytics at SRH Heidelberg with a GPA of 1.9 and will be available full time from April 2027. I already work at Picnic as a Shopper, picking orders, checking item quality, raising stock alerts and slotting shelves, so I see every day how much the hub depends on good data. What draws me to this program is the promise in your posting: own a real part of the business from day one and build the solution yourself rather than only presenting it.",
            "That is how I have worked so far. In a six month collaboration with eRay GmbH I owned a forecasting pipeline for four lake water quality indicators. When the model kept producing impossible values, I did not just tune it harder; I dug into the water chemistry with the project team, set realistic limits, removed unreliable sensors and compared six models before choosing CatBoost. The forecasts reached R squared 0.86 on dissolved oxygen and 0.81 on pH. Demand forecasting in your Logistics domain is a problem of the same shape: noisy real world data where the business needs numbers it can trust.",
            "I also enjoy turning data into decisions. I built a cloud pipeline in Python, SQL, BigQuery, dbt and Airflow that joins live aircraft positions with airport and weather data across more than 128 thousand records, refreshes itself every 15 minutes and showed that air traffic drops 4.4 times in heavy rain. In my CreditIQ project I delivered a Streamlit decision tool for a finance manager and cut the false rejection rate from 44 percent to 16.7 percent while keeping accuracy at 75 percent, documenting the trade off so it could be defended to a regulator.",
            "Before my Master's I worked for a year and a half as a software developer in India, where I shipped React features for internal dashboards used daily across the company and migrated a client application to React without a single production incident. I am fluent in English, my German is at B1 and improving, and I was a Finalist of the USAII Global AI Hackathon 2026 at Graduate Level. I would welcome the chance to show how I could take ownership of a problem at Picnic.",
        ],
    },
]
