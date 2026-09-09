# Minimalist Task & Productivity Hub ⚡

[![Python Version](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)
[![Framework](https://img.shields.io/badge/framework-Flask%203.x-green.svg)](https://flask.palletsprojects.com/)
[![Database](https://img.shields.io/badge/database-SQLite3-lightgrey.svg)](https://www.sqlite.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

An enterprise-grade, lightweight, single-page productivity ecosystem designed to minimize cognitive load and maximize deep work. This platform integrates real-time time tracking, asynchronous operational task execution, and long-term milestone planning into a highly optimized, responsive CSS Grid dashboard.

---

## 🏛️ System Architecture & Workflow

The platform leverages an asynchronous client-server model utilizing Python's lightweight WSGI framework coupled with a relational database layer for persistent atomic state retention.



text
  [ User Interface ]  ---> (HTTP POST/GET) --->  [ Flask Controller (app.py) ]
          ^                                                   |
          |--- (Jinja2 Dynamic Render) <--- [ SQLite3 Database (database.db) ]

## Key Architectural implementation:

State Persistence: SQLite3 database layer with integrated data-integrity table initializers.
UI Responsiveness: Dual-column asymmetric CSS Grid structure paired with media query breakpoints for cross-platform compliance.
RESTful Emulation: Clean server-side HTML form action processing loops providing seamless redirects and immediate data updates.

## 🚀 Core Features Matrix
Feature ModuleTechnical Stack ImplementationFunctional DeliverableCustom Micro-TimerJavaScript (Vanilla Engine)Real-time user-defined focus countdown with instant state clearing.
Chronological TimetableHTML5 Time API & SQLite3 SortingLinear daily agenda tracking sorted sequentially by morning-to-night timestamps.
Reactive BacklogCSS Pseudo-classes & REST EndpointsDynamic workflow checklists with state toggles (0 or 1) for clean visual completion.
Multi-Tiered PlannerDOM Session Storage & Jinja2 ConditionalsUnified navigation engine tracking daily execution alongside weekly/monthly goals.
Dynamic InsightsServer-Side Third-Party API RequestsNon-blocking external requests fetches streaming real-time motivational telemetry.Adaptive UI LayerCSS Root Variables & Browser LocalStoragePermanent local caching of dark/light theme properties avoiding refresh flicker.

## 🛠️ Local Environment Installation
Follow these steps to deploy and test the development instance locally:
PrerequisitesEnsure you have Python 3.10 or higher installed on your host system.
1. Initialize Source TreeClone the repository source to your working directory:Bashgit clone [https://github.com/SnehaKumariArya/Minimalist-Hub.git](https://github.com/SnehaKumariArya/Minimalist-Hub.git)
cd Minimalist-Hub
2. Dependency AllocationInstall required structural requirements via the package manager:Bashpip install -r requirements.txt
3. Initialize & ExecuteRun the startup script to trigger automated SQLite table creation and initialize the local loop:Bashpython app.py
Once initialized, forward your web browser terminal to the active loop interface: http://127.0.0.1:5000/.
