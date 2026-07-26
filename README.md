⚖️ Nyaya Mitra Portal – Syntax Squad Legal AIAutomating & Fast-Tracking Decade-Old Case Backlogs for the Indian JudiciaryThe Nyaya Mitra Portal is a data-driven legal-tech platform built to support and automate the real-world Nyaya Mitra Scheme under the Department of Justice, Ministry of Law & Justice, Government of India. Designed to fulfill the constitutional mandate of Article 39-A (Free and Fair Access to Justice), the system provides an intelligent workspace for legal officers to actively identify, track, and clear court cases languishing in district and subordinate courts for over 10 to 15 years.
📌 Features🔐 Role-Based Identity & Access Control: Secure portal access tailored for judicial agents and system administrators.
📊 Intelligent Case Analytics & Filtering: Automatically categorizes cases, calculates exact pendency lifespans from filing dates, and highlights critical entries exceeding the 10-year threshold.🛠️ Bottleneck Identification: Pinpoints administrative delays such as undelivered summons, missing witnesses, or pending legal aid requirements.
🏛️ Lok Adalat Referral Bridge: One-click functionality to fast-track eligible civil, matrimonial, or property disputes to Alternative Dispute Resolution (ADR) hubs.
📋 Persistent Action Audit Trail: Maintains a transparent log of all actions taken by a Nyaya Mitra officer for reporting to District Judges.⚡ Lightweight & Portable Data Engine: Utilizes db.json as a schema-less, fast flat-file database for quick prototyping, rapid querying, and easy deployment.🛠️ Tech StackComponentTechnology UsedFrontendHTML5, Tailwind CSS, Vanilla JavaScript (ES6+)Backend APIPython (Flask) / JSON ServerData Storagedb.json (Flat-File JSON Store)UI AestheticsFontAwesome Icons, Glassmorphism Styling📁 Repository StructurePlaintext├── db.json              # Primary database holding users, case entries, and action logs
├── app.py               # Backend Flask controller and routing logic
├── index.html           # Main user interface & dashboard screen
├── script.js            # Asynchronous JavaScript (AJAX) handling dynamic UI updates
├── style.css            # Custom CSS animations and Tailwind overrides
└── README.md            # Project documentation
⚙️ How It Works InternallyPlaintext[User / Nyaya Mitra] 
       │
       ▼
[index.html (Dashboard UI)] ──(AJAX Requests via script.js)──► [app.py / Backend Route]
                                                                      │
                                                                      ▼
[Updated UI Rendered] ◄──(Parsed Output & Logs)─────────────── [db.json Data Store]
Ingestion & Parsing: Case metrics are read from db.json. The engine computes total years pending.Filtering: Cases with years_pending >= 10 are flagged with critical status alerts.Action Execution: When a Nyaya Mitra officer executes a step (e.g., Refer to Lok Adalat), an asynchronous request appends a new record to the action_logs array in db.json without reloading the page.🗄️ Database Schema (db.json) ExampleJSON{
  "users": [
    {
      "id": 1,
      "username": "legal_officer_ramana",
      "role": "Nyaya Mitra",
      "district": "Anantapur"
    }
  ],
  "cases": [
    {
      "case_id": "CN-2014-8942",
      "court": "District Subordinate Court",
      "years_pending": 12,
      "case_type": "Civil Land Dispute",
      "status": "Critical Pendency",
      "bottleneck": "Summons Undelivered to Primary Witness",
      "litigant_group": "Marginalized / Low-Income"
    }
  ],
  "action_logs": [
    {
      "log_id": 101,
      "case_id": "CN-2014-8942",
      "action_executed": "Referred to Lok Adalat Hub",
      "timestamp": "2026-05-27"
    }
  ]
}
🚀 Getting StartedPrerequisitesPython 3.x installed on your machine.Modern web browser (Chrome, Edge, Firefox).Setup InstructionsClone the Repository:Bashgit clone https://github.com/your-username/syntax-squad-legal-ai.git
cd syntax-squad-legal-ai
Install Dependencies:Bashpip install flask
Run the Application:Bashpython app.py
Access the Dashboard:Open your browser and navigate to [http://127.0.0.1:5000/](http://127.0.0.1:5000/).
