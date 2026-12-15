# CHAPTER 5: RESULTS AND DISCUSSIONS

## 5.1 User Interface Representation and Brief Description of Modules

The Online Crime Reporting System delivers role-segregated interfaces through React Router DOM 7 (`src/App.jsx`). Table 5.1 maps the primary application modules, frontend routes, and underlying React page components verified in `src/pages/`.

Table 5.1: Verified Frontend Modules and Route Mapping

| Module | Route Path | Component File | Primary Functionality |
|---|---|---|---|
| Authentication | `/` (and `/auth/login`) | `Login.jsx` | Email/password login with toggleable SVG CAPTCHA |
| Multi-Step Signup | `/auth/signup`, `/auth/verify-otp`, `/auth/complete-signup` | `SignupStep1.jsx`, `VerifyOTP.jsx`, `CompleteSignup.jsx` | 3-step registration with email OTP and mnemonic generation |
| Password Recovery | `/auth/forgot-password`, `/auth/forgot-otp`, `/auth/forgot-key`, `/auth/reset-password` | `ForgotPassword.jsx`, `ForgotOTP.jsx`, `ForgotKey.jsx`, `ResetPassword.jsx` | Dual recovery via 6-digit OTP or `@dnd-kit/core` mnemonic |
| Citizen Dashboard | `/user/home`, `/user/pages/profile` | `Home.jsx`, `Profile.jsx` | Citizen landing portal and profile management |
| FIR Filing & Tracking | `/user/fir/file-fir`, `/user/fir/my-firs`, `/user/fir/my-fir-details/:id` | `FileFIR.jsx`, `MyFIRs.jsx`, `MyFIRDetails.jsx` | Draft/submit FIRs with geolocation and view/edit details |
| Public Records & Tips | `/user/fir/fir-records`, `/user/fir/fir-details/:id`, `/user/pages/safety-tips` | `FIRRecords.jsx`, `FIRDetails.jsx`, `SafetyTips.jsx` | Browse approved/solved FIRs and vote on safety tips |
| Admin Dashboard | `/admin/dashboard`, `/admin/fir/manage`, `/admin/fir/details/:id` | `Dashboard.jsx`, `ManageFIRs.jsx`, `AdminFIRDetails.jsx` | Live statistics and FIR moderation (`Approved`/`Solved`/`Rejected`) |
| Admin Governance | `/admin/users/manage`, `/admin/tips/manage`, `/admin/messages`, `/admin/settings` | `ManageUsers.jsx`, `ManageTips.jsx`, `ContactMessages.jsx`, `SiteSettings.jsx` | User blocking/deletion, tips CRUD, inquiries, runtime toggles |

## 5.2 Snapshots of System with Brief Detail of Each

The following placeholder frames reserve space for genuine application screenshots of the key citizen and administrative interfaces. Each frame is sized so two screenshots and their captions fit cleanly per page.

### 5.2.1 Citizen Authentication and FIR Filing Interfaces

Figure 5.1 reserves space for the primary Citizen Login screen (`/`), demonstrating email/password authentication, dynamic SVG CAPTCHA integration, and links to multi-step signup and password recovery.

![Citizen Login and CAPTCHA Verification Interface](fig_5_1_placeholder_login.png)

Figure 5.2 reserves space for the Online FIR Filing interface (`/user/fir/file-fir`), illustrating structured incident metadata fields, category-based priority handling, geolocation verification, local draft saving, and evidence image upload.

![Online FIR Filing Form with Evidence Upload](fig_5_2_placeholder_file_fir.png)

<!-- PAGEBREAK -->

### 5.2.2 Administrative Moderation and Public Records Interfaces

Figure 5.3 reserves space for the Police Administrator Dashboard (`/admin/dashboard`), displaying live aggregate counts of total, pending, approved, solved, and rejected FIRs alongside registered citizen totals.

![Police Administrator Statistics and Moderation Dashboard](fig_5_3_placeholder_admin_dash.png)

Figure 5.4 reserves space for the Public FIR Records portal (`/user/fir/fir-records`), showing sanitized `Approved` and `Solved` case summaries synchronized from `FIRPublicRecord` for community transparency.

![Public Approved and Solved FIR Records Portal](fig_5_4_placeholder_public_db.png)

## 5.3 Back-End Representation

The backend persistence layer is powered by MongoDB Atlas and Mongoose 9 (`server/models/`), comprising eight collections with enforced schemas, indexes, and referential links. Table 5.2 summarizes the verified backend collections, primary indexes, and operational roles.

Table 5.2: Verified MongoDB Collections and Indexing Structure

| Collection (`Model`) | Key Fields & References | Indexes | Operational Purpose |
|---|---|---|---|
| `users` (`User`) | `full_name`, `email`, `phone_number`, `aadhaar_number`, `password_hash`, `recovery_key_hash`, `status`, `failed_attempts` | `email` (unique), `aadhaar_number` (sparse unique), `phone_number` | Stores citizen accounts, security counters, and encrypted recovery keys |
| `staffs` (`Staff`) | `full_name`, `dob`, `email`, `password_hash`, `recovery_key_hash`, `role` (`admin`) | `email` (unique) | Isolates police administrator credentials from citizen records |
| `firrecords` (`FIRRecord`) | `user_id` (ref `User`), `title`, `category`, `priority`, `incident_date`, `city`, `status`, `images[0..3]` | `user_id`, `category`, `city`, `status` | Primary private store for all citizen-submitted FIRs |
| `firpublicrecords` (`FIRPublicRecord`) | `fir_id` (ref `FIRRecord`), `city`, `category`, `incident_datetime`, `status`, `description`, `admin_review` | `fir_id`, `category`, `city`, `status` | Sanitized public mirror of `Approved` and `Solved` FIRs |
| `safetytips` (`SafetyTip`) | `title`, `category`, `short_description`, `content`, `likes_count` | `category` | Stores categorized community safety advisories |
| `usertipvotes` (`UserTipVote`) | `user_id` (ref `User`), `tip_id` (ref `SafetyTip`), `vote_type` | Compound unique `(user_id, tip_id)` | Enforces one vote per citizen per safety tip |
| `usermessages` (`UserMessage`) | `user_id` (nullable ref `User`), `name`, `email`, `subject`, `message`, `status` | `user_id`, `status` | Stores contact/feedback submissions for admin review |
| `reports` (`Report`) | `reporter_id`, `user_id`, `fir_id`, `reason` | Default `_id` | Tracks flagged users or FIRs reported for abuse |

All API responses return structured JSON payloads with standard HTTP status codes (`200`, `201`, `400`, `401`, `403`, `404`, `429`, `500`), while `server/server.js` exposes `/api/health` and `/api/test-smtp` diagnostic endpoints to verify backend and SMTP readiness without exposing sensitive credentials.

### 5.3.1 Verified Runtime Configuration and Diagnostic Payloads

Runtime system governance is persisted in `server/config/settings.json`, which stores four boolean flags (`maintenanceMode`, `firSubmission`, `userRegistration`, and `captchaEnabled`) initialized automatically by `adminController.initSettings()` if missing. When `GET /api/health` is queried by `ServerStatusContext.jsx`, `server/server.js` returns a structured JSON heartbeat (`status: "ok"`, `message`, and ISO `timestamp`). Similarly, `GET /api/admin/stats` returns live MongoDB document counts (`totalFIRs`, `pendingFIRs`, `approvedFIRs`, `solvedFIRs`, `rejectedFIRs`, and `totalUsers`) computed via `countDocuments({})`.

### 5.1.1 Module-by-Module Functional Walkthrough

1. **Citizen Portal (`Home.jsx`, `FileFIR.jsx`, `MyFIRs.jsx`, `FIRRecords.jsx`)**: Upon logging in, citizens land on `Home.jsx`, which provides quick navigation to file a new FIR, review personal submissions, browse public crime records, or read safety advisories. `FileFIR.jsx` supports local draft saving, category selection (triggering server-side priority assignment), geolocation permission checks, and multi-image evidence upload. `MyFIRs.jsx` and `MyFIRDetails.jsx` display live status badges and official administrator review notes, allowing edits while status remains `Pending`.
2. **Community Safety & Contact (`SafetyTips.jsx`, `Contact.jsx`, `Profile.jsx`)**: Citizens filter safety tips across four categories (`cyber safety`, `women safety`, `traffic safety`, `general awareness`) and cast `like`/`dislike` votes backed by `UserTipVote`. `Contact.jsx` allows both guests and authenticated users to submit inquiries to administrators.
3. **Police Admin Console (`Dashboard.jsx`, `ManageFIRs.jsx`, `ManageUsers.jsx`, `SiteSettings.jsx`)**: Administrators view real-time aggregate counts on `Dashboard.jsx`, filter and moderate FIRs in `ManageFIRs.jsx` and `AdminFIRDetails.jsx`, block/unblock or delete accounts in `ManageUsers.jsx`, curate safety tips in `ManageTips.jsx`, triage citizen messages in `ContactMessages.jsx`, and toggle global operational flags in `SiteSettings.jsx`.

### 5.1.2 Administrative Moderation and User Lifecycle Flows

In the administrative console, `ManageFIRs.jsx` fetches filtered records from `GET /api/admin/firs` and routes staff to `AdminFIRDetails.jsx` for full evidence inspection, complainant verification, and status updates (`Approved`, `Solved`, `Rejected`). Simultaneously, `ManageUsers.jsx` allows administrators to inspect `reports_count` and account status, toggle `blocked` states via `PUT /api/admin/user/:id/block`, or permanently remove malicious accounts via `DELETE /api/admin/user/:id`. In `ContactMessages.jsx`, administrators can triage citizen inquiries (`unread`, `read`, `replied`) and escalate abusive senders directly into the `Report` collection.
