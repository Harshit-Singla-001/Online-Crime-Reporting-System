# Screenshot Insertion Guide — Online Crime Reporting System

This guide explains how to replace the four single-click placeholder boxes in **Chapter 5 (Section 5.2)** of `Online_Crime_Reporting_System_Report.docx` with genuine application screenshots without shifting report pagination.

## How to Replace a Placeholder in Microsoft Word

1. Open `Online_Crime_Reporting_System_Report.docx` in Microsoft Word.
2. Navigate to **Section 5.2** (Arabic pages `41–44`).
3. **Right-click** the dashed placeholder box (`[INSERT PROJECT SCREENSHOT HERE]`) → **Change Picture** → **This Device...** and select your captured PNG/JPG screenshot.
   - *Alternative*: Click the placeholder box once, press `Delete`, and paste your screenshot (`Ctrl+V`).
4. Resize only if needed so **2 screenshots** remain on the page (around `5.6 in × 3.5 in` each).

## Required Screenshots (2 Per Page, 4 Total)

| Figure | Page | Target Route / URL | Required UI Elements to Capture | Privacy / Redaction Notes |
|---|---|---|---|---|
| **Figure 5.1** | 41 | `http://localhost:5173/` (`Login.jsx`) | Email/password fields, login button, SVG CAPTCHA widget (when `captchaEnabled: true`), signup/forgot-password links. | Do not show real personal emails or passwords. |
| **Figure 5.2** | 42 | `http://localhost:5173/user/fir/file-fir` (`FileFIR.jsx`) | FIR title, category dropdown, incident date/time, city/address fields, Save Draft button, and evidence upload area. | Use synthetic/sample incident text only. |
| **Figure 5.3** | 43 | `http://localhost:5173/admin/dashboard` (`Dashboard.jsx`) | Live statistics cards (`Total FIRs`, `Pending`, `Approved`, `Solved`, `Rejected`, `Total Users`) and admin navigation links. | Use seeded demo data (`admin@crs.com`). |
| **Figure 5.4** | 44 | `http://localhost:5173/user/fir/fir-records` (`FIRRecords.jsx`) | Public list/cards of `Approved` and `Solved` FIRs with city/category filters. | Ensure no private citizen PII is visible. |

## Launching the App Locally for Capture

1. Start the backend from `d:\crs\server` (`npm run dev`, listening on port `5000`) with a valid `MONGODB_URI` in `server/.env`.
2. Start the frontend from `d:\crs` (`npm run dev`, listening on `http://localhost:5173`).
3. Log in using the seeded demo credentials documented in `README.md`.
