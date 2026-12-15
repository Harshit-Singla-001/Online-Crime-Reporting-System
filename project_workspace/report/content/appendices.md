# APPENDICES

## Appendix A: Environment Variables Reference (No Secrets)

Table A.1 lists the configuration variables required by the frontend (`.env.example`) and backend (`server/.env.example`) environments. Secret values are intentionally omitted.

Table A.1: Environment Variables Reference

| Scope | Variable Name | Purpose |
|---|---|---|
| Frontend | `VITE_API_URL` | Base URL of the Express REST API (e.g., `http://localhost:5000/api`) |
| Backend | `PORT` | HTTP listening port for the Express server (default `5000`) |
| Backend | `NODE_ENV` | Runtime environment mode (`development` or `production`) |
| Backend | `MONGODB_URI` | MongoDB Atlas / MongoDB connection string |
| Backend | `JWT_SECRET` | Secret key used to sign JWTs and derive AES-256-CBC encryption key |
| Backend | `EMAIL_USER` | SMTP authentication username for Brevo relay |
| Backend | `EMAIL_PASS` | SMTP authentication password/key for Brevo relay |
| Backend | `SENDER_EMAIL` | Verified sender email address for OTP and status notifications |
| Backend | `FRONTEND_URL` | Allowed frontend origin URL for CORS configuration |

## Appendix B: Development Scripts and Commands

Table B.1 summarizes the verified npm scripts defined in `package.json` and `server/package.json`.

Table B.1: Verified Project NPM Scripts

| Workspace | Command | Description |
|---|---|---|
| Root (`d:\crs`) | `npm run dev` | Starts the Vite development server on port `5173` |
| Root (`d:\crs`) | `npm run build` | Compiles optimized production bundle into `dist/` |
| Root (`d:\crs`) | `npm run lint` | Runs ESLint across frontend source files |
| Server (`d:\crs\server`) | `npm run dev` | Starts Express backend with `nodemon` (ignoring `settings.json`) |
| Server (`d:\crs\server`) | `npm start` | Starts Express backend in standard Node.js mode (`node server.js`) |

## Appendix C: Repository Directory Structure

Table C.1 summarizes the verified top-level directory organization of the Online Crime Reporting System repository.

Table C.1: Verified Repository Directory Structure

| Directory Path | Scope | Contents |
|---|---|---|
| `src/pages/auth/` | Frontend | 7 authentication, OTP, and mnemonic recovery pages |
| `src/pages/user/` | Frontend | 12 citizen portal, FIR filing, public records, and safety tip pages |
| `src/pages/admin/` | Frontend | 9 police administrator dashboard, moderation, and settings pages |
| `src/components/` | Frontend | Reusable `Navbar`, `Footer`, `Captcha`, `ProtectedRoute`, `ServerStatusAlert` |
| `src/context/` | Frontend | `AuthContext.jsx` and `ServerStatusContext.jsx` |
| `server/models/` | Backend | 8 Mongoose schema definitions (`User`, `Staff`, `FIRRecord`, etc.) |
| `server/controllers/` | Backend | 6 REST controller modules (`auth`, `fir`, `admin`, `user`, `tip`, `message`) |
| `server/routes/` | Backend | 4 Express route modules (`auth`, `user`, `admin`, `public`) |
| `server/middleware/` | Backend | `authMiddleware.js` and `rateLimitMiddleware.js` |
| `server/utils/` | Backend | `captcha.js`, `mailer.js`, `recovery.js`, `seedData.js` |

## Appendix D: Verified HTTP Status Codes and Error Handling

Table D.1 documents the standardized HTTP status codes returned across the Express 5 REST API (`server/controllers/` and `server/middleware/`).

Table D.1: Verified HTTP Status Codes in OCRS

| Status Code | Meaning | Triggering Condition in OCRS |
|---|---|---|
| `200 OK` | Request succeeded | Successful login, profile fetch, FIR list, stats retrieval, or status update |
| `201 Created` | Resource created | Successful FIR submission (`POST /api/user/fir/file`) or tip creation |
| `400 Bad Request` | Validation failure | Invalid name/phone/email, weak password, Multer file limit, or missing fields |
| `401 Unauthorized` | Authentication failure | Missing, expired, or invalid JWT token in cookie or `Authorization` header |
| `403 Forbidden` | Authorization / toggle block | Non-admin hitting `/api/admin/*`, locked account, or disabled `firSubmission` |
| `404 Not Found` | Missing resource | Requested FIR, user, safety tip, or message ID does not exist in MongoDB |
| `429 Too Many Requests` | Rate limit exceeded | More than 20 requests within 15 minutes to `/api/auth/*` from a single IP |
| `500 Internal Server Error` | Unhandled server exception | Global Express error handler or SMTP/database failure |
