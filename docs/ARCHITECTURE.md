# Phone360 — Cahier d'Architecture Exhaustif 

## 1. 7 Vecteurs d'Ingestion (exhaustif)
### V1: Caller ID / Annuaire Global
- Endpoints mobiles émulés (X-Requested-With, session token rotation, User-Agent mobile authentique).
- Truecaller, Eyecon, Sync.me, Getcontact, Whoscall, CIA App, Whitepages : scraping headless + APIs publiques.
### V2: Messageries / VoIP
- WhatsApp Web / Protocole QR + WebSocket personnalisé ; Telegram Contacts / Bot API ; Signal (non indexable par design) ; Viber, Skype, Line, WeChat. Vérification via existence avatar, statut public.
### V3: Identité Sociale & Cross-Platform
- Facebook Lookup, Instagram Graph (via recherche publique), LinkedIn Sales Navigator, X/Twitter, Pinterest, PayPal/Venmo. Association email/numéro via patterns d'URL et recherches dork.
### V4: Télécoms / HLR
- Twilio Lookup, Numverify, AbstractAPI, Telnyx. MNO/MVNO, ligne type, HLR status, SIM swap detection, portabilité.
### V5: Moteurs Recherche / Archives
- Google Dorking automatisé (site:, inurl:, intitle:), Bing, Yandex, DuckDuckGo, Wayback Machine (CDX API, snapshots).
### V6: Bases Incidents Cyber
- HaveIBeenPwned (k-Anonymity), DeHashed, BreachDirectory, Leak-Lookup. Corrélation historique des identifiants exposés.
### V7: Marketplaces / Annonces / Entreprises
- Plateformes d'e-commerce locales, annonces classées (Leboncoin, OLX, Craigslist, etc.), registres d'entreprises (SIREN, ORBIS).

## 2. Stack & Performance
- Frontend : Next.js 14 App Router, React 18, TailwindCSS, Lucide Icons, Server-Sent Events.
- Backend : FastAPI + Uvicorn + HTTPX (AsyncIO) + AsyncRedis (streaming résilient).
- 30+ connecteurs asynchrones via asyncio.gather avec sémaphores de concurrence.
- Rotation proxy résidentiels + Puppeteer-Extra-Stealth + 2Captcha/Anti-Captcha.

## 3. Fusion & Score de Confiance
Schéma JSON normalisé universel (voir `docs/schema.json`).
Score : `Score = Σ(w_i * c_i) / Σw_i` avec poids : Télécoms 0.30, Social 0.25, Caller ID 0.15, Breach 0.10, Search 0.10, Market 0.05, IM 0.05.

## 4. Design UI / UX
- Dashboard Dark Mode, cartes interactives par vecteur, vue graphe de relations (D3.js / React-Flow), indicateurs d'état par connecteur, exports PDF/JSON/CSV.

## 5. Code Prototype
Voir `/home/user/phone360/backend/main.py` et `/home/user/phone360/frontend/app/page.tsx`.
