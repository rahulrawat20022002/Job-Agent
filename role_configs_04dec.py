"""Role configurations for the 4 December 2026 run (fresh search, full time only).

Rah's live instruction, 4 Dec 2026, in chat: ignore the old Notion drafted
backlog (14 Werkstudent rows that the full time only rule forbids
submitting) and search for new full time roles from scratch. The 28 July
2026 backlog gate was therefore bypassed for this run only, on Rah's
explicit live instruction. The 14 old rows were not changed.

Scope: 4 December 2026 full time only rule plus 26 August 2026 AI Engineer
and AI Evaluation narrowing. Entry, junior, graduate or unstated seniority.

Top cut, 3 roles, Germany tier, ranked by Best for overlap then recency:
  1. Aleph Alpha Research GmbH, Heidelberg, AI R&D Software Engineer,
     Multilinguality. Posted 4 Dec 2026. EN posting -> EN track. German:
     not required, a plus. Source Indeed (the run's 1 Indeed slot). Apply
     via Ashby company portal.
  2. Infios, Bremen, Machine Learning Engineer, KI Sprachmodelle LLM. Seen
     on LinkedIn about 1 week old. DE posting -> DE track. Language bar:
     very good German OR English. Applications only via the company
     careers page -> company-portal.
  3. Machine Learning Reply GmbH, Muenchen, Junior AI Application Engineer,
     AI Products LLM and RAG. Seen 23 Nov 2026. DE posting -> DE track.
     Language bar: very good German and English, a real risk at B1.
     Source LinkedIn. Apply method to be checked in the submission pass.

Honesty notes: Aleph Alpha asks for PyTorch, Ray or Flyte, and LLM post
training; Infios asks for LLM training or adaptation. None of those are in
master-projects.md, so they are not claimed anywhere below.
"""

from role_configs import (
    ERAY_BULLETS_EN,
    ERAY_BULLETS_DE,
    DIABETES_BULLETS_EN,
    DIABETES_BULLETS_DE,
    CERT_NVIDIA,
    CERT_AWS,
    CERT_GOOGLE,
    CERT_NVIDIA_DE,
    CERT_AWS_DE,
    CERT_GOOGLE_DE,
    ACH_USAII_EN,
    ACH_USAII_DE,
    P_RAG_EN,
    P_RAG_DE,
    P_CREDITIQ_EN,
    P_CREDITIQ_DE,
)


CONFIGS_04DEC = [
    {
        "folder": "Aleph Alpha Heidelberg AI RD Software Engineer Multilinguality",
        "company": "Aleph Alpha Research GmbH",
        "lang": "en",
        "location": "Heidelberg",
        "apply_link": "https://jobs.ashbyhq.com/AlephAlpha/09c49a02-8923-447c-ba08-816b571a57cd",
        "apply_method": "company-portal",
        "source": "Indeed",
        "german_level": "none",
        "tag": "Data Science Master's Student | Multilingual EN and DE RAG and LLM Evaluation | Python + LangGraph",
        "role_strip": "AI R&D Software Engineer, Multilinguality",
        "cl_date": "4 December 2026",
        "cl_subject": "AI R&D Software Engineer, Multilinguality, Heidelberg",
        "profile": "Data Science Master's student at SRH Heidelberg, based in Mannheim, focused on multilingual LLM systems and their evaluation. I built a multi agent RAG system that answers German questions from English sources through a shared multilingual embedding space, with language detection, language matched preprocessing and per language evaluation on a paired EN and DE labelled set. I scored answers with an independent LLM as Judge running on a different model from the generator, and reported retrieval and generation metrics overall and per language. Available full time from April 2027.",
        "experience_bullets": ERAY_BULLETS_EN,
        "projects": [P_RAG_EN, P_CREDITIQ_EN],
        "research_bullets": DIABETES_BULLETS_EN,
        "certifications": [CERT_NVIDIA, CERT_AWS, CERT_GOOGLE],
        "achievements": [ACH_USAII_EN],
        "cl_paragraphs": [
            "I am writing to apply for the AI R&D Software Engineer, Multilinguality position at Aleph Alpha Research in Heidelberg. I am a Data Science Master's student at SRH Heidelberg, based in Mannheim, and making language models work reliably beyond English, and measuring whether they do, is the problem I have spent the most time on.",
            "In my multi agent RAG project I took an English only system and made it serve German speakers without duplicating the corpus. I moved retrieval to a shared multilingual embedding space so a German query retrieves English sources and is answered in German, and built a LanguageAgent that centralises seeded language detection with a confidence floor, routes text to language matched spaCy pipelines with a multilingual fallback, and records the language of every chunk so evaluation can be sliced by language.",
            "Evaluation is where I put the most care. I built an LLM as Judge that scores answers on 5 dimensions, including language quality, in JSON mode at temperature 0, and ran it on a different local model from the generator to remove self preference bias, with a hard failure if the judge model is missing. Next to it, an EvalAgent reports 5 retrieval metrics and 4 generation metrics, including language match rate, overall and per language on a paired EN and DE labelled set. Your focus on evaluation harnesses and model based judges that work reliably beyond English is the part of this role I am most eager to grow into.",
            "I write tested, maintainable Python: my CreditIQ fairness project ships with unit tests at 100 percent branch coverage. I have not yet trained or post trained foundation models at scale, and I would bring a strong evaluation and data quality mindset to learn that stack with your team. I am fluent in English, my German is B1 and in progress, and I am available full time from April 2027. I would welcome the chance to talk about how I could contribute to the Multilinguality team.",
        ],
    },
    {
        "folder": "Infios Bremen Machine Learning Engineer KI Sprachmodelle LLM",
        "company": "Infios",
        "lang": "de",
        "location": "Bremen",
        "apply_link": "https://de.linkedin.com/jobs/view/machine-learning-engineer-%E2%80%93-ki-sprachmodelle-llm-m-w-d-at-infios-4494377802",
        "apply_method": "company-portal",
        "source": "LinkedIn",
        "german_level": "none",
        "tag": "Masterstudent Data Science | LLM Evaluation, RAG und Schutzmechanismen | Python + LangGraph",
        "role_strip": "Machine Learning Engineer, KI Sprachmodelle LLM",
        "cl_date": "4. Dezember 2026",
        "cl_subject": "Machine Learning Engineer, KI Sprachmodelle LLM, Bremen",
        "profile": "Masterstudent der Data Science an der SRH Heidelberg mit Sitz in Mannheim, Schwerpunkt auf lokal betriebenen Sprachmodellen und deren nachvollziehbarer Bewertung. Ich habe ein Multi Agent RAG System gebaut, das Retrieval, Generierung, Bewertung und Evaluation vollständig lokal mit offenen Modellen über Ollama ausführt, mit einem unabhängigen LLM as Judge auf einem anderen Modell als dem Generator und Retrieval Metriken wie nDCG@k und MRR. Vollzeit verfügbar ab April 2027.",
        "experience_bullets": ERAY_BULLETS_DE,
        "projects": [P_RAG_DE, P_CREDITIQ_DE],
        "research_bullets": DIABETES_BULLETS_DE,
        "certifications": [CERT_NVIDIA_DE, CERT_AWS_DE, CERT_GOOGLE_DE],
        "achievements": [ACH_USAII_DE],
        "cl_paragraphs": [
            "hiermit bewerbe ich mich als Machine Learning Engineer für KI Sprachmodelle bei Infios in Bremen. Ich studiere Data Science im Master an der SRH Heidelberg und lebe in Mannheim. Offene Sprachmodelle in eigener Infrastruktur zu betreiben und nachvollziehbar zu messen, wie gut sie im Vergleich abschneiden, ist genau die Arbeit, die ich in meinen Projekten gemacht habe.",
            "In meinem Multi Agent RAG Projekt laufen Retrieval, Generierung, Bewertung und Evaluation vollständig lokal mit offenen Modellen über Ollama, mit Pinecone als einzigem externen Dienst. Die Antwortqualität bewertet ein LLM as Judge auf 5 Dimensionen im JSON Modus bei Temperatur 0. Damit das Modell sich nicht selbst bevorzugt, läuft der Judge auf Qwen2.5 14B und der Generator auf Mistral 7B, und ein fehlendes Judge Modell führt zu einem harten Fehler statt zu einem stillen Rückfall.",
            "Für die Wissensanbindung habe ich hybrides Retrieval mit BM25 und dichter Vektorsuche gebaut und ein mehrsprachiges Embedding Modell eingesetzt, sodass deutsche Anfragen englische Quellen finden. Ein EvalAgent misst 5 Retrieval Metriken, darunter MRR und nDCG@k, und 4 Generierungsmetriken, insgesamt und pro Sprache. Diese Erfahrung mit Testreihen und Kennzahlen möchte ich bei Ihnen für den Vergleich von Modellen, Embeddings und Reranking einbringen.",
            "Fine Tuning und Quantisierung von Modellen habe ich bisher nicht produktiv umgesetzt und möchte diese Themen bei Ihnen vertiefen. In meinem CreditIQ Projekt habe ich gezeigt, dass ich sauber und statistisch fundiert arbeite: Fairness Metriken, ein dokumentierter Zielkonflikt zwischen Fairness und Genauigkeit sowie Unit Tests mit 100 Prozent Branch Coverage. Ich spreche fließend Englisch, mein Deutsch liegt bei B1 und wird weiter ausgebaut, und ich bin ab April 2027 in Vollzeit verfügbar. Über ein persönliches Gespräch freue ich mich.",
        ],
    },
    {
        "folder": "Machine Learning Reply Muenchen Junior AI Application Engineer LLM RAG",
        "company": "Machine Learning Reply GmbH",
        "lang": "de",
        "location": "München",
        "apply_link": "https://de.linkedin.com/jobs/view/junior-ai-application-engineer-%E2%80%93-ai-products-llm-rag-m-f-d-at-machine-learning-reply-gmbh-4494107126",
        "apply_method": "company-portal",
        "source": "LinkedIn",
        "german_level": "C1",
        "tag": "Masterstudent Data Science | LLM Anwendungen, RAG und Evaluation | Python + LangGraph + Pinecone",
        "role_strip": "Junior AI Application Engineer, AI Products LLM und RAG",
        "cl_date": "4. Dezember 2026",
        "cl_subject": "Junior AI Application Engineer, AI Products LLM und RAG, München",
        "profile": "Masterstudent der Data Science an der SRH Heidelberg mit Sitz in Mannheim und praktischer Erfahrung im Bau von LLM Anwendungen mit RAG, Vektordatenbanken und systematischer Evaluation. Ich habe ein Multi Agent RAG System mit LangGraph und Pinecone gebaut, inklusive LLM as Judge und Retrieval Metriken, sowie eine Streamlit Entscheidungshilfe mit LLM generierter Erklärung für eine Finanzanwendung ausgeliefert. Vollzeit verfügbar ab April 2027.",
        "experience_bullets": ERAY_BULLETS_DE,
        "projects": [P_RAG_DE, P_CREDITIQ_DE],
        "research_bullets": DIABETES_BULLETS_DE,
        "certifications": [CERT_NVIDIA_DE, CERT_AWS_DE, CERT_GOOGLE_DE],
        "achievements": [ACH_USAII_DE],
        "cl_paragraphs": [
            "hiermit bewerbe ich mich als Junior AI Application Engineer für AI Products mit Schwerpunkt LLM und RAG bei Machine Learning Reply in München. Ich studiere Data Science im Master an der SRH Heidelberg und lebe in Mannheim. KI Fähigkeiten in nutzbare Anwendungen zu überführen und deren Qualität messbar zu machen, ist das, woran ich in meinen Projekten gearbeitet habe.",
            "In meinem Multi Agent RAG Projekt habe ich mit LangGraph und Pinecone ein Policy Analysesystem gebaut, das hybrides Retrieval mit BM25 und dichter Vektorsuche nutzt und deutsche Anfragen über einen mehrsprachigen Vektorraum aus englischen Quellen beantwortet. Die Antwortqualität bewertet ein LLM as Judge auf einem anderen Modell als dem Generator, und ein EvalAgent misst Retrieval und Generierungsmetriken insgesamt und pro Sprache. Das deckt sich mit Ihrem Fokus auf RAG, Vektordatenbanken sowie Evaluation und Optimierung von LLM Systemen.",
            "In meinem CreditIQ Projekt habe ich ein Modell bis zur nutzbaren Anwendung gebracht: eine Streamlit Entscheidungshilfe mit Empfehlung und verständlicher, LLM generierter Erklärung, Unit Tests mit 100 Prozent Branch Coverage und vollständiger Dokumentation zu EU AI Act und DSGVO. Bei eRay GmbH habe ich als Data Scientist eine Forecasting Pipeline mit Orchestrator und Gate Checks gebaut.",
            "Ich arbeite sicher in Python und besitze das AWS Academy Cloud Foundations sowie das NVIDIA Zertifikat zu LLM Anwendungen. Ich spreche fließend Englisch, mein Deutsch liegt bei B1 und wird aktiv weiter ausgebaut. Ab April 2027 bin ich in Vollzeit verfügbar. Ich freue mich darauf, mich in einem persönlichen Gespräch vorzustellen.",
        ],
    },
]
