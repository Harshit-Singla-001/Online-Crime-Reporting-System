# CHAPTER 1: INTRODUCTION

## 1.1 Introduction to Project

Public safety and timely law enforcement response are foundational pillars of modern civic governance. In conventional policing workflows, citizens who witness or experience a crime must physically visit a local police station, wait for an officer to record their statement manually in a First Information Report (FIR) register, and repeatedly follow up in person or by telephone to learn the status of their complaint. While paper-based and legacy station-bound processes remain legally established in many jurisdictions, they frequently suffer from geographical inconvenience, inconsistent data formatting, delayed prioritization of urgent incidents, and limited transparency for complainants.

The **Online Crime Reporting System (OCRS)** addresses these operational bottlenecks by providing a centralized, browser-accessible web platform built on the MERN stack—MongoDB, Express.js, React, and Node.js [1]–[4]. Designed as a role-based digital portal, OCRS enables verified citizens to submit structured crime reports remotely, attach photographic evidence, track administrative review decisions in real time, and access curated community safety resources. Simultaneously, it equips police administrators with a unified moderation console to evaluate incoming FIRs, update investigation statuses, publish sanitized public records of approved and solved cases, and govern platform-wide operational toggles.

Beyond basic form submission, OCRS integrates layered security and usability mechanisms directly into its architecture. User onboarding employs a three-step email One-Time Password (OTP) verification pipeline, while authentication combines HTTP-only cookie and Bearer JSON Web Token (JWT) sessions with IP-based rate limiting, failed-attempt account lockouts, and toggleable SVG CAPTCHA challenges. For account recovery, the platform implements a 10-word mnemonic recovery phrase encrypted with AES-256-CBC and verified through an interactive drag-and-drop interface. Together, these capabilities establish a cohesive, evidence-driven prototype for digital civic reporting.

## 1.2 Project Category

The Online Crime Reporting System falls under the **Internet-Based / Full-Stack Web Application Development** and **E-Governance Systems** categories. Specifically, it is an interactive, database-backed client–server web application utilizing a Single Page Application (SPA) frontend and a RESTful API backend:

- **Frontend Presentation Tier**: Built with React 19, Vite 8, React Router DOM 7, and Bootstrap 5 / React Bootstrap 2 to deliver responsive, role-segmented user interfaces across desktop and mobile viewports.
- **Backend Application Tier**: Built with Node.js and Express 5, exposing modular REST endpoints (`/api/auth`, `/api/user`, `/api/admin`, and `/api/public`) protected by JWT verification, role-based access control (`adminOnly`), and `express-rate-limit` middleware.
- **Data Persistence Tier**: Built on MongoDB Atlas via Mongoose 9 Object Data Modeling (ODM), enforcing structured schemas, pre-validation hooks, unique/sparse indexes, and relational document references across eight collections.

## 1.3 Objectives and Scope of the Project

### 1.3.1 Primary Objectives

The development of OCRS is guided by the following measurable objectives:

1. **Digitize Incident Reporting**: Provide citizens with a structured online FIR submission workflow capturing incident title, category, date, time, city, full address, complainant current address, suspect/witness descriptions, and up to three image evidence files.
2. **Automate Case Prioritization**: Implement deterministic server-side priority assignment (`High`, `Medium`, `Low`) based on crime category (`Missing Person` and `Assault` as `High`; `Theft` as `Medium`; `Cyber Crime` and `Other` as `Low`) via Mongoose schema pre-validation hooks.
3. **Ensure Real-Time Transparency**: Enable citizens to monitor live FIR status transitions (`Pending`, `Approved`, `Solved`, `Rejected`) alongside official administrator review comments, while mirroring approved and solved cases to a searchable public database.
4. **Strengthen Authentication and Recovery**: Protect user accounts against brute-force and automated attacks using bcrypt password hashing, JWT session tokens, rate limiting (20 requests per 15 minutes on authentication routes), 5-attempt lockout, SVG CAPTCHA, and dual password-recovery paths (email OTP and 10-word mnemonic verification).
5. **Centralize Administrative Moderation**: Equip police administrators with live case statistics, FIR status moderation, user blocking/deletion controls, safety tip CRUD management, citizen query handling, and runtime configuration toggles (`maintenanceMode`, `firSubmission`, `userRegistration`, `captchaEnabled`).

### 1.3.2 Project Scope

**Inclusions**:
- Citizen registration with optional Aadhaar/PAN metadata, email OTP verification, and 10-word mnemonic key generation.
- Authenticated FIR filing with client-side draft persistence, browser geolocation permission check, and Multer-backed image upload (up to 3 JPEG/JPG/PNG files, max 5 MB each) with `freeimage.host` integration.
- Citizen dashboard for viewing and editing `Pending` FIRs, browsing public approved/solved FIRs, voting (`like`/`dislike`) on safety tips, and submitting contact messages.
- Police administrator dashboard for viewing aggregate metrics, moderating FIRs, managing users, managing safety tips, handling contact messages, and updating runtime site settings.

**Exclusions**:
- Direct integration with external government identity verification APIs (e.g., live UIDAI Aadhaar or NSDL PAN verification); identity numbers are stored and validated format-wise within the application database.
- Real-time WebSocket chat or live GPS patrol-unit dispatch tracking.
- Automated unit/integration test suites in the current repository baseline (verified manually and via API/build inspection).

## 1.4 Problem Formulation and Identification of Need

Traditional crime reporting systems exhibit several structural weaknesses that hinder both citizens and law enforcement personnel:

1. **Accessibility Barriers**: Victims or witnesses who are elderly, differently abled, traveling, or fearful of retaliation may hesitate to visit a police station in person for non-emergency or cyber-related incidents.
2. **Data Inconsistency and Loss**: Handwritten or unstructured complaint logs frequently omit critical metadata such as standardized crime categories, exact incident timestamps, or corroborating evidence attachments, delaying downstream investigation.
3. **Lack of Status Visibility**: Once a physical complaint is lodged, complainants rarely have a self-service mechanism to verify whether their report is under review, approved, resolved, or rejected with reasons.
4. **Administrative Overhead**: Reviewing unorganized complaints, answering repetitive status inquiries, and publishing community safety advisories manually consume significant staff hours.
5. **Security and Spam Risks**: Naive web forms without rate limiting, CAPTCHA, or account lockout are vulnerable to automated spam submissions, credential stuffing, and unauthorized status tampering.

These challenges establish a clear need for a secure, structured, and transparent web-based crime reporting portal that standardizes data capture at the source while enforcing strict role-based moderation.

## 1.5 Existing System and Literature Review

Existing crime reporting mechanisms generally fall into two categories: manual station-based registers and early-generation static e-governance portals.

In manual systems, complainants dictate their statement to a duty officer, who transcribes it into physical ledgers. While human-assisted intake allows immediate clarification, it lacks remote accessibility, automated indexing, and digital evidence attachment. Retrieval of historical records across jurisdictions requires manual ledger searches.

Early-generation web portals often provide basic HTML contact forms or downloadable PDF forms that must be printed and submitted physically. Research and industry evaluations of digital policing platforms highlight several recurring limitations in legacy portals: weak session security, absence of multi-factor or mnemonic recovery options, poor mobile responsiveness, and lack of public-facing transparency dashboards [5], [6]. Furthermore, many academic prototypes omit brute-force defenses such as IP rate limiting and failed-attempt lockouts, leaving authentication endpoints exposed.

Modern web architectures based on React and Express.js address these limitations by decoupling the interactive client interface from a stateless, token-authenticated REST API [2], [3]. Using Mongoose schemas with explicit indexes (`user_id`, `category`, `city`, `status`) ensures fast filtered queries even as record volumes grow [4].

## 1.6 Proposed System

The proposed **Online Crime Reporting System (OCRS)** replaces fragmented manual workflows with a cohesive three-tier MERN web application. Citizens interact with a responsive React 19 Single Page Application styled with Bootstrap 5, communicating over HTTPS/JSON with an Express 5 REST API backed by MongoDB Atlas.

Key architectural pillars of the proposed system include:

- **Dual-Collection FIR Visibility Model**: Private complainant details and full addresses are stored in `FIRRecord`, while only sanitized fields (`fir_id`, `city`, `category`, `incident_datetime`, `status`, `description`, `admin_review`) are mirrored to `FIRPublicRecord` when an administrator marks a case as `Approved` or `Solved`.
- **Layered Authentication Defense**: Combines `bcryptjs` password hashing, JWT tokens (via HTTP-only cookies and `Authorization: Bearer` headers), `express-rate-limit` (20 requests per 15 minutes on `/api/auth`), 5-attempt account lockouts, and toggleable `svg-captcha` tokens.
- **Resilient Account Recovery**: Users can reset forgotten passwords either via a 6-digit email OTP dispatched through Brevo SMTP (`nodemailer`) or by reconstructing their AES-256-CBC encrypted 10-word mnemonic phrase using a `@dnd-kit/core` drag-and-drop board seeded with decoy words.
- **Runtime Operational Governance**: Administrators can enable `maintenanceMode` or toggle `firSubmission`, `userRegistration`, and `captchaEnabled` in `server/config/settings.json` directly from the Admin Console.

## 1.7 Unique Features of the System

Table 1.1 summarizes the distinctive capabilities verified in the OCRS codebase that differentiate it from conventional crime-reporting prototypes.

Table 1.1: Unique Features Verified in the OCRS Codebase

| Feature | Technical Implementation | Operational Benefit |
|---|---|---|
| Dynamic Priority Assignment | `FIRRecord` Mongoose `pre('validate')` hook maps `Missing Person` / `Assault` to `High`, `Theft` to `Medium`, and others to `Low`. | Eliminates manual triage errors and highlights urgent cases immediately. |
| Drag-and-Drop Mnemonic Recovery | 10-word phrase from 50-word pool encrypted via AES-256-CBC (`crypto`) and verified with `@dnd-kit/core`. | Enables secure password recovery even when email access is unavailable. |
| Dual-Collection Public Sync | `adminController.updateFIRStatus` mirrors `Approved`/`Solved` FIRs into `FIRPublicRecord` and removes `Pending`/`Rejected` ones. | Protects citizen PII while maintaining public transparency. |
| Geolocation Origin Check | `FileFIR.jsx` and `firController.js` check browser geolocation permission before accepting FIR submission. | Discourages anonymous spam and verifies incident submission context. |
| Runtime Feature Toggles | `server/config/settings.json` read/written by `adminController` and enforced in `authController` and `firController`. | Allows instant lockdown of registration or FIR filing without redeployment. |
| Automated Account Lockout | `failed_attempts` counter locks accounts for 7 days after 5 consecutive failures; `authMiddleware` auto-unblocks on expiry. | Mitigates credential-stuffing attacks without permanent admin burden. |

## 1.8 Organization of the Report

The remainder of this report is structured into five technical chapters followed by references and essential appendices:
- **Chapter 2 (Requirement Analysis and System Specification)** evaluates technical, economical, and operational feasibility, specifies functional and non-functional requirements, details client/server validation rules, and outlines the Iterative Incremental SDLC model.
- **Chapter 3 (System Design)** presents the three-tier MERN architecture, Data Flow Diagrams (Level 0 and Level 1), Data Dictionary, UML Use Case and Sequence diagrams, REST API endpoint specifications, and MongoDB ER/schema design.
- **Chapter 4 (Implementation, Testing, and Maintenance)** documents the technology stack, coding standards, core security and FIR module implementations, 12-week project schedule, and structured system test cases.
- **Chapter 5 (Results and Discussions)** maps frontend routes to React components, provides replaceable screenshot frames for key citizen and administrative workflows, and summarizes backend persistence structures.
- **Chapter 6 (Conclusion and Future Scope)** synthesizes project achievements, engineering learnings, current limitations, and future enhancement pathways.

Each chapter builds progressively from problem definition and requirement specification to architectural design, verified code implementation, and empirical system results, ensuring complete traceability between user needs and implemented software artifacts.
