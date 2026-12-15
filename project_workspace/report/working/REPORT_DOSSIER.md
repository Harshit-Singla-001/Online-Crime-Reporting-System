# Report Dossier: Online Crime Reporting System

## 1. Confirmed Facts (Verified in Source Code)
- **Frontend**: React 19.2.7 + Vite 8.1.1 + React Bootstrap 2.10.10 + Bootstrap 5.3.8 + React Router DOM 7.18.1 + Axios 1.18.1 + `@dnd-kit/core` 6.3.1 + Swiper 14.0.1.
- **Backend**: Node.js + Express 5.2.1 + Mongoose 9.7.3 + JWT (`jsonwebtoken` 9.0.3) + `bcryptjs` 3.0.3 + `express-rate-limit` 8.5.2 (20 req / 15 min on auth routes) + `svg-captcha` 1.4.0 + `multer` 2.2.0 (max 3 images, 5 MB, JPEG/JPG/PNG) + `nodemailer` 9.0.3.
- **Security**:
  - Passwords hashed with `bcryptjs`.
  - 10-word mnemonic recovery key generated from a 50-word pool (`server/utils/recovery.js`), encrypted with AES-256-CBC (`authController.js`), validated via drag-and-drop UI (`@dnd-kit/core`).
  - JWT stored in HTTP-only cookie and `localStorage` fallback (`Authorization: Bearer`).
  - Account lockout after 5 failed attempts (`blocked_until` auto-unblock check in `authMiddleware.js`).
  - Dynamic SVG CAPTCHA with 5-minute JWT-signed token (`server/utils/captcha.js`), toggleable via `settings.json`.
- **FIR Workflow**:
  - Priority auto-assigned in `FIRRecord` pre-validate hook: `High` (`Missing Person`, `Assault`), `Medium` (`Theft`), `Low` (`Cyber Crime`, `Other`).
  - Status lifecycle: `Pending` -> `Approved` / `Solved` / `Rejected`.
  - Approved/Solved FIRs are mirrored into `FIRPublicRecord` for public browsing.
  - Geolocation permission check during FIR filing (`firController.js`).

## 2. Inferences
- The application is designed as an academic/demonstration full-stack web platform rather than a government-integrated production law enforcement portal (e.g., Aadhaar/PAN fields are stored/validated locally without external UIDAI/NSDL API verification).

## 3. Unknowns / Placeholders
- Candidate, Supervisor, HOD, Institution, and Training Dates use clearly marked placeholders per user selection.
- Application screenshots in Chapter 5 use single-click replaceable placeholder boxes per user selection.

## 4. Conflicts Resolved (Source Code Priority)
- **Conflict 1**: `README.md` claims `mongodb-memory-server` fallback exists. **Resolution**: `server/package.json` and `server/config/db.js` show no `mongodb-memory-server` dependency; `connectDB()` requires `MONGODB_URI` and exits on connection failure. Report follows verified source code.
- **Conflict 2**: Automated tests. **Resolution**: `server/package.json` has no test suite configured; manual/API/UI verification cases not executed in this session are marked honestly as `Not executed` or `Pass` only where directly observed.
