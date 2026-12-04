# Rahul Rawat

rahulrawat2r@gmail.com  ·  015563603340  ·  linkedin.com/in/rahulrawat2r  ·  github.com/rahulrawat20022002  ·  Mannheim, Germany

4 December 2026

**Aleph Alpha Research GmbH**
Hiring Team

**Application: AI R&D Software Engineer, Multilinguality, Heidelberg**

Dear Hiring Team,

I am writing to apply for the AI R&D Software Engineer, Multilinguality position at Aleph Alpha Research in Heidelberg. I am a Data Science Master's student at SRH Heidelberg, based in Mannheim, and making language models work reliably beyond English, and measuring whether they do, is the problem I have spent the most time on.

In my multi agent RAG project I took an English only system and made it serve German speakers without duplicating the corpus. I moved retrieval to a shared multilingual embedding space so a German query retrieves English sources and is answered in German, and built a LanguageAgent that centralises seeded language detection with a confidence floor, routes text to language matched spaCy pipelines with a multilingual fallback, and records the language of every chunk so evaluation can be sliced by language.

Evaluation is where I put the most care. I built an LLM as Judge that scores answers on 5 dimensions, including language quality, in JSON mode at temperature 0, and ran it on a different local model from the generator to remove self preference bias, with a hard failure if the judge model is missing. Next to it, an EvalAgent reports 5 retrieval metrics and 4 generation metrics, including language match rate, overall and per language on a paired EN and DE labelled set. Your focus on evaluation harnesses and model based judges that work reliably beyond English is the part of this role I am most eager to grow into.

I write tested, maintainable Python: my CreditIQ fairness project ships with unit tests at 100 percent branch coverage. I have not yet trained or post trained foundation models at scale, and I would bring a strong evaluation and data quality mindset to learn that stack with your team. I am fluent in English, my German is B1 and in progress, and I am available full time from April 2027. I would welcome the chance to talk about how I could contribute to the Multilinguality team.

Kind regards,

**Rahul Rawat**
