# CHAPTER 2: REQUIREMENT ANALYSIS AND SYSTEM SPECIFICATION

## 2.1 Feasibility Study

Before committing to full-scale implementation, a feasibility study was conducted across technical, economical, and operational dimensions to verify that the Online Crime Reporting System could be built, deployed, and maintained reliably within academic and practical constraints.

### 2.1.1 Technical Feasibility

The technical stack selected for OCRS—MongoDB, Express.js, React, and Node.js—is mature, open-source, and widely supported across Windows, Linux, and cloud hosting platforms. All core dependencies verified in `package.json` and `server/package.json` (React 19.2.7, Vite 8.1.1, Express 5.2.1, Mongoose 9.7.3, `jsonwebtoken` 9.0.3, `bcryptjs` 3.0.3) are actively maintained and require only a standard Node.js LTS runtime and internet connectivity to MongoDB Atlas and Brevo SMTP.

Client-side state management uses standard React Context (`AuthContext`, `ServerStatusContext`) without heavy external state libraries, while server-side image uploads leverage `multer` with local disk staging and `freeimage.host` REST integration. Consequently, the system is technically feasible with minimal hardware overhead.

### 2.1.2 Economical Feasibility

Because OCRS relies exclusively on open-source frameworks and free-tier-compatible cloud services (MongoDB Atlas free cluster, Brevo SMTP relay, Vite/Vercel static hosting, and `freeimage.host` image hosting), software licensing costs are zero. Development requires only a standard personal computer or laptop with Node.js and a modern web browser. Compared to the recurring costs of physical paper registers, manual archiving, and in-person clerical overhead, the digital system offers a highly favorable cost-to-benefit ratio.

### 2.1.3 Operational Feasibility

OCRS is designed around familiar web patterns: a clean Bootstrap 5 navigation bar, form-based FIR filing with inline validation, local draft saving so users do not lose progress, and clear status badges (`Pending`, `Approved`, `Solved`, `Rejected`). Administrators operate through a dedicated `/admin/*` dashboard with single-click moderation modals, user block/unblock toggles, and real-time site settings. Minimal training is required for either citizens or administrative staff to adopt the system effectively.

## 2.2 Software Requirement Specification (SRS)

### 2.2.1 Data Requirements

The system manages structured entities stored in MongoDB collections via Mongoose schemas:
- **Citizen (`User`)**: Full name, optional date of birth, sparse-unique Aadhaar number, optional PAN number, address, 10-digit phone number, unique lowercase email, bcrypt password hash, AES-256-CBC encrypted 10-word recovery key, role (`user`/`admin`), status (`active`/`suspended`/`blocked`), failed login counter, lockout timestamp, and report count.
- **Administrator (`Staff`)**: Full name, required date of birth, phone number, email, password hash, encrypted recovery key, role (`admin`), and account status.
- **Incident (`FIRRecord` & `FIRPublicRecord`)**: Reference to complainant `user_id`, title, category (`Theft`, `Assault`, `Missing Person`, `Cyber Crime`, `Other`), auto-computed priority (`Low`, `Medium`, `High`), description, incident date and time, city, full address, complainant current address, optional suspect/witness descriptions, status, administrator review notes, and up to three image URLs.
- **Community & Moderation (`SafetyTip`, `UserTipVote`, `UserMessage`, `Report`)**: Categorized safety advisories, unique per-user tip votes, citizen contact inquiries, and abuse/harassment reports.

### 2.2.2 Functional Requirements

1. **User Onboarding & Authentication**:
   - Three-step signup: Step 1 validates name/phone/email and dispatches a 6-digit OTP via email (`signupToken` valid for 10 minutes); Step 2 verifies OTP; Step 3 captures password, optional Aadhaar/PAN/DOB/address, and generates a 10-word mnemonic key.
   - Login validates email, password, and optional SVG CAPTCHA; issues JWT via HTTP-only cookie and JSON response.
   - Password recovery supports both 6-digit email OTP verification and drag-and-drop 10-word mnemonic verification.
2. **Citizen FIR Management**:
   - File new FIRs with required fields, geolocation permission check, and up to 3 image uploads (JPEG/JPG/PNG, max 5 MB each).
   - Save and resume local FIR drafts in browser storage.
   - View personal FIRs (`MyFIRs`), inspect details (`MyFIRDetails`), and edit `Pending` FIRs.
   - Browse and filter public `Approved` and `Solved` FIRs (`FIRRecords`, `FIRDetails`).
3. **Community Engagement**:
   - Browse safety tips by category (`cyber safety`, `women safety`, `traffic safety`, `general awareness`) and cast `like`/`dislike` votes.
   - Submit contact/feedback messages via `/user/pages/contact`.
4. **Administrative Control Panel**:
   - View live statistics (`totalFIRs`, `pendingFIRs`, `approvedFIRs`, `solvedFIRs`, `rejectedFIRs`, `totalUsers`).
   - Filter and moderate FIRs, update status, and attach official `admin_review` comments.
   - View registered users, toggle `blocked` status, or delete user accounts.
   - Create, edit, and delete safety tips; manage citizen messages (`unread`, `read`, `replied`) and report abusive users.
   - Toggle global settings (`maintenanceMode`, `firSubmission`, `userRegistration`, `captchaEnabled`).

### 2.2.3 Non-Functional Requirements

- **Performance**: Indexed MongoDB queries on `user_id`, `category`, `city`, `status`, and `phone_number` ensure responsive filtering. Vite bundles frontend assets with tree-shaking and fast HMR during development.
- **Dependability & Availability**: `ServerStatusContext` and `ServerStatusAlert` monitor backend `/api/health` availability and inform users gracefully if the API is unreachable.
- **Maintainability**: Clean separation of concerns across `routes/`, `controllers/`, `models/`, `middleware/`, and `utils/` on the backend, and `pages/`, `components/`, `context/`, and `styles/` on the frontend.
- **Security**: Passwords hashed with `bcryptjs` (cost factor 10–12); JWT verified on all protected routes; `authLimiter` restricts `/api/auth` to 20 requests per 15 minutes per IP; 5 consecutive failed logins trigger a 7-day lockout; `adminOnly` middleware blocks non-admin access to `/api/admin/*`.
- **Look-and-Feel**: Consistent dark-themed civic interface (`bg-primary-dark`) built with Bootstrap 5, React Bootstrap 2, React Icons, and Swiper carousels.

### 2.2.4 Hardware and Software Specifications

Table 2.1 lists the minimum development and runtime environment specifications for OCRS.

Table 2.1: Hardware and Software Specifications

| Component | Minimum Specification | Verified Project Environment |
|---|---|---|
| Processor | Dual-Core 2.0 GHz or higher | x64 Multi-Core Workstation |
| RAM | 4 GB minimum (8 GB recommended) | 8 GB+ System Memory |
| Storage | 500 MB free space for dependencies | Local SSD Workspace |
| Operating System | Windows 10/11, macOS, or Linux | Windows (PowerShell / Node.js) |
| Runtime | Node.js LTS (v18+ recommended) | Node.js + npm |
| Database | MongoDB Atlas or MongoDB Server | MongoDB Atlas (Mongoose 9.7.3) |
| Browser | Modern ES6+ Browser | Chrome / Edge / Firefox |

## 2.3 Validation

Input validation is enforced symmetrically on both the React client and the Express/Mongoose server to prevent malformed or malicious payloads:

- **Identity & Contact Validation**: `authController.signupStep1` enforces alphabetic-only `full_name` (letters and spaces only), standard email syntax, and exact 10-digit numeric `phone_number`.
- **Password Strength**: `isStrongPassword()` requires a minimum length of 8 characters containing at least one uppercase letter, one lowercase letter, one digit, and one special character.
- **Upload Validation**: `multer` restricts evidence uploads to `.jpeg`, `.jpg`, and `.png` MIME types/extensions, caps file size at 5 MB per file, and `FIRRecord` enforces `arrayLimit` (maximum 3 images).
- **Schema & Hook Validation**: Mongoose enforces `enum` constraints on `category`, `priority`, `status`, and `vote_type`, while `Report` uses a custom `pre('validate')` hook ensuring at least one of `user_id` or `fir_id` is supplied.
- **CAPTCHA & Geolocation**: `validateCaptcha()` verifies short-lived 5-minute JWT-signed CAPTCHA tokens, and `firController.fileFIR` rejects submissions where browser geolocation is supported but explicitly denied.

## 2.4 Expected Hurdles

During system design and integration, several technical hurdles were anticipated and mitigated:

1. **Sparse Unique Index Collisions on Optional Aadhaar**: Storing `null` for users without an Aadhaar number causes MongoDB unique index collisions. *Mitigation*: `server.js` runs a database self-heal routine on startup (`User.updateMany({ aadhaar_number: null }, { $unset: { aadhaar_number: 1 } })`) so the `sparse: true` unique index functions properly.
2. **SMTP Latency Blocking HTTP Responses**: Awaiting `nodemailer` SMTP calls during signup can cause request timeouts. *Mitigation*: `authController.js` dispatches OTP emails asynchronously with `.catch()` error logging so the API responds immediately.
3. **DNS Resolution for MongoDB Atlas SRV**: Local networks occasionally fail `querySrv ECONNREFUSED` lookups. *Mitigation*: `server/config/db.js` explicitly configures reliable DNS resolvers (`8.8.8.8`, `8.8.4.4`, `1.1.1.1`) before calling `mongoose.connect()`.
4. **Cross-Origin Cookie vs. Bearer Token Reliability**: Browser third-party cookie restrictions between separate frontend/backend ports can drop HTTP-only cookies. *Mitigation*: `AuthContext.jsx` and `authMiddleware.js` support both HTTP-only cookies and `localStorage` `Authorization: Bearer` headers seamlessly.

## 2.5 SDLC Model Used

The **Iterative Incremental Software Development Life Cycle (SDLC)** model was adopted for OCRS. Rather than attempting to finalize every feature in a single monolithic waterfall pass, development was structured into three functional increments—(1) Authentication & Security Core, (2) Citizen FIR Filing & Evidence Engine, and (3) Administrative Moderation & Community Portal—each passing through requirement refinement, design, implementation, verification, and deployment. Figure 2.1 illustrates this iterative workflow.

![Iterative Incremental SDLC Model Adopted for OCRS](fig_2_1_sdlc_iterative.png)

### 2.3.1 Comprehensive Validation Rules Matrix

Table 2.2 consolidates the client-side and server-side validation rules enforced across authentication, FIR submission, and community modules.

Table 2.2: Verified Input and Schema Validation Rules

| Module | Field / Parameter | Validation Rule | Enforcement Location |
|---|---|---|---|
| Signup Step 1 | `full_name` | Required; alphabetic characters and spaces only | `authController.signupStep1` |
| Signup Step 1 | `phone_number` | Required; exactly 10 numeric digits | `authController.signupStep1` |
| Signup Step 1 | `email` | Required; valid email syntax; unique in `User` | `authController.signupStep1`, `User.js` |
| Complete Signup | `password` | Min 8 chars; 1 uppercase, 1 lowercase, 1 digit, 1 special char | `authController.isStrongPassword` |
| Login / Signup | `captchaAnswer` | Must match 5-minute JWT-signed `captchaToken` when enabled | `utils/captcha.js` |
| FIR Filing | `category` | Must be one of `Theft`, `Assault`, `Missing Person`, `Cyber Crime`, `Other` | `FIRRecord.js` |
| FIR Filing | `images` | Max 3 files; JPEG/JPG/PNG only; max 5 MB per file | `firController.js` (`multer`) |
| FIR Filing | `geolocation` | Rejects if browser supports geolocation but permission is denied | `firController.fileFIR` |
| Contact Message | `message` | Required; minimum length of 10 characters | `UserMessage.js` |
| Tip Voting | `(user_id, tip_id)` | Compound unique index prevents duplicate votes per user/tip | `UserTipVote.js` |
| Abuse Report | `user_id` / `fir_id` | Custom `pre('validate')` requires at least one target ID | `Report.js` |

## 2.6 Security Requirements and Threat Mitigation Analysis

Because crime reporting portals handle sensitive personal information (addresses, contact numbers, Aadhaar/PAN references, and incident narratives), OCRS incorporates explicit security controls mapped to common web application threats [6]:

Table 2.3: Security Controls and Threat Mitigation Mapping

| Threat Category | Vulnerability Risk | OCRS Mitigation Implemented | Verified Source Module |
|---|---|---|---|
| Broken Access Control | Unauthorized access to admin moderation or private FIRs | JWT verification (`protect`) and `adminOnly` role guard; `ProtectedRoute` on React client | `authMiddleware.js`, `ProtectedRoute.jsx` |
| Credential Stuffing | Automated brute-force password guessing | IP rate limiting (`20` requests / `15` min) and 5-attempt 7-day account lockout | `rateLimitMiddleware.js`, `authController.js` |
| Weak Credential Storage | Plaintext password or recovery phrase exposure | `bcryptjs` salted hashing for passwords; AES-256-CBC encryption for 10-word recovery keys | `authController.js`, `server.js` |
| Automated Bot Abuse | Spam registrations and login flooding | Toggleable `svg-captcha` challenge backed by 5-minute JWT-signed validation tokens | `utils/captcha.js`, `Captcha.jsx` |
| Unrestricted File Upload | Malicious executables or oversized payloads | `multer` restricts uploads to `.jpeg`/`.jpg`/`.png`, max `5 MB` per file, max `3` files | `firController.js`, `FIRRecord.js` |
| Cross-Origin Misuse | Unauthorized third-party API requests | Configured `cors` middleware with `credentials: true` and explicit `FRONTEND_URL` | `server.js` |

### 2.6.1 Defense-in-Depth Operational Summary

By combining transport-level protections (`cors`, `express-rate-limit`), cryptographic primitives (`bcryptjs`, `jsonwebtoken`, AES-256-CBC), schema-level constraints (Mongoose `enum`, `unique`, `sparse`, and `pre('validate')` hooks), and runtime administrative toggles (`settings.json`), OCRS establishes a defense-in-depth posture. Even if an attacker bypasses client-side React form validation, the Express API and Mongoose ODM independently reject malformed payloads, unauthorized role escalations, and brute-force authentication attempts.
