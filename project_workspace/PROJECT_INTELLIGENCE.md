# Project Intelligence Dossier: Online Crime Reporting System

## 1. Project Metadata
- **Project Name**: Online Crime Reporting System (OCRS)
- **Repository Root**: `d:\crs`
- **Architecture**: MERN Stack (MongoDB, Express.js v5, React v19 + Vite v8, Node.js)
- **Deployment Config**: `vercel.json` (frontend SPA), Node/Express backend (`server/server.js`)

## 2. Tech Stack (Verified from `package.json` & `server/package.json`)
### Frontend
- React `19.2.7`, React DOM `19.2.7`, Vite `8.1.1`, React Router DOM `7.18.1`
- React Bootstrap `2.10.10`, Bootstrap `5.3.8`, React Icons `5.7.0`
- Axios `1.18.1`, `@dnd-kit/core` `6.3.1`, Swiper `14.0.1`
- ESLint `10.6.0`

### Backend & Database
- Node.js (CommonJS), Express `5.2.1`, Mongoose `9.7.3`
- Auth & Security: `jsonwebtoken` `9.0.3`, `bcryptjs` `3.0.3`, `express-rate-limit` `8.5.2`, `svg-captcha` `1.4.0`, Node `crypto` (AES-256-CBC for recovery key encryption)
- File Upload & Media: `multer` `2.2.0` (max 3 images, 5 MB each, JPEG/JPG/PNG) + `freeimage.host` API integration
- Email & Config: `nodemailer` `9.0.3` (Brevo SMTP relay), `dotenv` `17.4.2`, `cors` `2.8.6`

## 3. Database Schema (Verified from `server/models/`)
1. `User`: `full_name`, `dob`, `aadhaar_number` (sparse unique), `pan_number`, `address`, `phone_number` (indexed), `email` (unique, lowercase), `password_hash`, `recovery_key_hash`, `role` (`user`/`admin`), `status` (`active`/`suspended`/`blocked`), `failed_attempts`, `blocked_until`, `last_login`, `profile_edited`, `reports_count`, timestamps.
2. `Staff`: `full_name`, `dob`, `phone_number`, `aadhaar_number`, `pan_number`, `address`, `email` (unique, lowercase), `password_hash`, `recovery_key_hash`, `role` (`admin`), `status`, `failed_attempts`, `last_login`, timestamps.
3. `FIRRecord`: `user_id` (ref `User`, indexed), `title`, `category` (`Theft`, `Assault`, `Missing Person`, `Cyber Crime`, `Other`, indexed), `priority` (`Low`, `Medium`, `High` — auto-derived via pre-validate hook), `description`, `incident_date`, `incident_time`, `city` (indexed), `full_address`, `current_address`, `suspect_description`, `witness_description`, `status` (`Pending`, `Approved`, `Solved`, `Rejected`, indexed), `admin_review`, `images` (max 3), timestamps.
4. `FIRPublicRecord`: `fir_id` (ref `FIRRecord`, indexed), `city` (indexed), `category` (indexed), `incident_datetime`, `status` (indexed), `description`, `admin_review`, `created_at`.
5. `SafetyTip`: `title`, `category` (`cyber safety`, `women safety`, `traffic safety`, `general awareness`, indexed), `content`, `short_description`, `likes_count`, timestamps.
6. `UserTipVote`: `user_id` (ref `User`), `tip_id` (ref `SafetyTip`), `vote_type` (`like`/`dislike`), compound unique index `(user_id, tip_id)`.
7. `UserMessage`: `user_id` (ref `User`, nullable, indexed), `name`, `email`, `subject`, `message` (minlength 10), `status` (`unread`/`read`/`replied`, indexed), `created_at`.
8. `Report`: `reporter_id` (ref `User`), `user_id` (ref `User`, nullable), `fir_id` (ref `FIRRecord`, nullable), `reason`, `created_at` (custom pre-validate requires `user_id` or `fir_id`).

## 4. API Endpoints (Verified from `server/routes/`)
- **Auth (`/api/auth`)**: `GET /captcha`, `GET /settings`, `POST /signup`, `POST /verify-otp`, `POST /complete-signup`, `POST /login`, `POST /logout`, `POST /forgot-password`, `POST /forgot-otp`, `POST /forgot-otp-verify`, `POST /forgot-key`, `POST /forgot-key-verify`, `POST /reset-password`, `GET /me`.
- **User (`/api/user`)**: `GET /profile`, `PUT /profile`, `POST /fir/file`, `GET /fir/my-firs`, `GET /fir/my-fir-details/:id`, `PUT /fir/edit/:id`, `POST /fir/report`, `POST /tips/:id/vote`, `GET /tips/:id/vote-status`, `POST /messages`.
- **Admin (`/api/admin`)**: `GET /stats`, `GET /firs`, `GET /fir/details/:id`, `PUT /fir/status/:id`, `GET /users`, `PUT /user/:id/block`, `DELETE /user/:id`, `GET /settings`, `PUT /settings`, `GET /profile`, `PUT /profile`, `GET /messages`, `PUT /messages/:id/status`, `DELETE /messages/:id`, `POST /messages/:id/report`, `POST /tips`, `PUT /tips/:id`, `DELETE /tips/:id`.
- **Public (`/api/public`)**: `GET /fir-records`, `GET /fir-details/:id`, `GET /tips`, `GET /tip-details/:id`.
- **System**: `GET /api/health`, `GET /health`, `GET /api/test-smtp`, `GET /`.

## 5. Evidence & Discrepancies
- `README.md` mentions `mongodb-memory-server` fallback, but `server/package.json` and `server/config/db.js` do not implement it (`connectDB` exits on `MONGODB_URI` failure).
- No automated unit/integration test suite exists in `package.json` or `server/package.json` (`"test": "echo \"Error: no test specified\" && exit 1"`).
- `server/config/settings.json` stores runtime toggles (`maintenanceMode`, `firSubmission`, `userRegistration`, `captchaEnabled`).
