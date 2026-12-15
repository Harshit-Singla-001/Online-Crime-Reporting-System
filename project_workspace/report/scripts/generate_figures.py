import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT_DIR = r"d:\crs\project_workspace\assets\figures"
os.makedirs(OUT_DIR, exist_ok=True)

plt.rcParams['font.family'] = 'DejaVu Sans'


def draw_box(ax, x, y, w, h, title, body="", fc="#EFF6FF", ec="#2563EB",
             title_bg="#2563EB", title_fg="#FFFFFF", body_fg="#1E293B",
             title_size=10, body_size=8.5, lw=1.6, radius=0.12):
    box = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0.02,rounding_size={radius}",
                         facecolor=fc, edgecolor=ec, linewidth=lw, zorder=2)
    ax.add_patch(box)
    if body:
        header_h = min(0.42, h * 0.34)
        hdr = FancyBboxPatch((x, y + h - header_h), w, header_h,
                             boxstyle=f"round,pad=0.02,rounding_size={radius*0.6}",
                             facecolor=title_bg, edgecolor=ec, linewidth=lw, zorder=3)
        ax.add_patch(hdr)
        ax.text(x + w / 2, y + h - header_h / 2, title, ha='center', va='center',
                fontsize=title_size, fontweight='bold', color=title_fg, zorder=4)
        ax.text(x + w / 2, y + (h - header_h) / 2, body, ha='center', va='center',
                fontsize=body_size, color=body_fg, linespacing=1.35, zorder=4)
    else:
        ax.text(x + w / 2, y + h / 2, title, ha='center', va='center',
                fontsize=title_size, fontweight='bold', color=body_fg, linespacing=1.3, zorder=4)


def draw_arrow(ax, p1, p2, label="", color="#334155", rad=0.0, lw=1.6,
               label_offset=(0, 0.14), style='-|>', ls='-'):
    arrow = FancyArrowPatch(p1, p2, arrowstyle=style, mutation_scale=14,
                            color=color, linewidth=lw, linestyle=ls,
                            connectionstyle=f"arc3,rad={rad}", zorder=5)
    ax.add_patch(arrow)
    if label:
        mx = (p1[0] + p2[0]) / 2 + label_offset[0]
        my = (p1[1] + p2[1]) / 2 + label_offset[1]
        ax.text(mx, my, label, ha='center', va='center', fontsize=8,
                fontweight='bold', color="#0F172A",
                bbox=dict(boxstyle='round,pad=0.18', facecolor='#FFFFFF', edgecolor='#CBD5E1', alpha=0.95),
                zorder=6)


def save_fig(fig, name, dpi=250):
    path = os.path.join(OUT_DIR, name)
    fig.savefig(path, dpi=dpi, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    print(f"Saved {path}")


# 1. Figure 2.1: Iterative Incremental SDLC Model
def make_fig_2_1():
    fig, ax = plt.subplots(figsize=(10, 5.2))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5.4)
    ax.axis('off')
    ax.text(5, 5.1, "Iterative Incremental SDLC Model Adopted for OCRS",
            ha='center', va='center', fontsize=13, fontweight='bold', color="#0F172A")

    phases = [
        ("1. Requirement\nAnalysis", "SRS, Role Matrix,\nSecurity Rules", "#EFF6FF", "#2563EB", "#2563EB"),
        ("2. System\nDesign", "MERN Architecture,\nMongoDB Schemas", "#EEF2FF", "#4F46E5", "#4F46E5"),
        ("3. Iterative\nImplementation", "Auth, FIR Engine,\nAdmin Moderation", "#ECFDF5", "#059669", "#059669"),
        ("4. Verification &\nValidation", "API Checks, RBAC,\nRate-Limit Audit", "#FEF3C7", "#D97706", "#D97706"),
        ("5. Deployment &\nMaintenance", "Vite Build, Config\nToggles, Monitoring", "#FFF1F2", "#E11D48", "#E11D48"),
    ]
    xs = [0.3, 2.25, 4.2, 6.15, 8.1]
    for (title, body, fc, ec, bg), x in zip(phases, xs):
        draw_box(ax, x, 2.35, 1.65, 1.9, title, body, fc=fc, ec=ec, title_bg=bg, title_size=9.5, body_size=8.2)

    for i in range(4):
        draw_arrow(ax, (xs[i] + 1.67, 3.3), (xs[i + 1] - 0.02, 3.3), color="#334155")

    # Increments bar at bottom
    increments = [
        ("Increment 1: Auth & Security", "OTP Signup, JWT, CAPTCHA,\nLockout & Mnemonic Key", "#DBEAFE", "#1D4ED8"),
        ("Increment 2: Citizen FIR Portal", "FIR Filing, Geolocation,\nEvidence Upload & Tracking", "#D1FAE5", "#047857"),
        ("Increment 3: Admin & Community", "Moderation, Public Records,\nSafety Tips & Settings", "#FEF3C7", "#B45309"),
    ]
    for idx, (t, b, fc, ec) in enumerate(increments):
        draw_box(ax, 0.35 + idx * 3.15, 0.35, 3.0, 1.3, t, b, fc=fc, ec=ec, title_bg=ec, title_size=8.6, body_size=7.8)

    draw_arrow(ax, (8.9, 2.3), (5.0, 1.75), label="Feedback & Refinement Loop", color="#64748B", rad=-0.12, ls='--', label_offset=(0, 0.25))
    save_fig(fig, "fig_2_1_sdlc_iterative.png")


# 2. Figure 3.1: Three-Tier MERN System Architecture
def make_fig_3_1():
    fig, ax = plt.subplots(figsize=(10.5, 6.0))
    ax.set_xlim(0, 10.5)
    ax.set_ylim(0, 6.2)
    ax.axis('off')
    ax.text(5.25, 5.9, "Three-Tier MERN System Architecture of OCRS",
            ha='center', va='center', fontsize=13, fontweight='bold', color="#0F172A")

    # Layer containers
    layers = [
        (0.3, 4.15, 9.9, 1.45, "Presentation Tier (React 19 + Vite 8 + Bootstrap 5)", "#EFF6FF", "#2563EB"),
        (0.3, 2.15, 9.9, 1.65, "Application & Security Tier (Node.js + Express 5 REST API)", "#ECFDF5", "#059669"),
        (0.3, 0.25, 9.9, 1.55, "Data & External Services Tier (MongoDB Atlas + Integrations)", "#FEF3C7", "#D97706"),
    ]
    for x, y, w, h, lbl, fc, ec in layers:
        rect = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.04,rounding_size=0.14",
                              facecolor=fc, edgecolor=ec, linewidth=1.8, alpha=0.55, zorder=1)
        ax.add_patch(rect)
        ax.text(x + 0.2, y + h - 0.18, lbl, ha='left', va='center', fontsize=9.5, fontweight='bold', color=ec, zorder=2)

    # Presentation boxes
    draw_box(ax, 0.6, 4.32, 2.1, 0.9, "Auth & Recovery UI", "Login, OTP, Captcha,\nDnd-Kit Mnemonic", fc="#FFFFFF", ec="#2563EB", title_bg="#2563EB", title_size=8.8, body_size=7.8)
    draw_box(ax, 2.95, 4.32, 2.2, 0.9, "Citizen Portal", "File FIR, Drafts,\nMy FIRs, Public DB", fc="#FFFFFF", ec="#2563EB", title_bg="#2563EB", title_size=8.8, body_size=7.8)
    draw_box(ax, 5.4, 4.32, 2.2, 0.9, "Admin Console", "Stats, FIR Moderation,\nUsers, Site Settings", fc="#FFFFFF", ec="#2563EB", title_bg="#2563EB", title_size=8.8, body_size=7.8)
    draw_box(ax, 7.85, 4.32, 2.05, 0.9, "Axios + Context", "AuthContext, JWT\nServerStatusMonitor", fc="#FFFFFF", ec="#2563EB", title_bg="#2563EB", title_size=8.8, body_size=7.8)

    # Application boxes
    draw_box(ax, 0.6, 2.32, 2.1, 1.05, "Security Middleware", "JWT Cookie/Bearer,\nRate Limit (20/15m),\nRBAC (adminOnly)", fc="#FFFFFF", ec="#059669", title_bg="#059669", title_size=8.8, body_size=7.6)
    draw_box(ax, 2.95, 2.32, 2.2, 1.05, "Auth Controller", "BcryptJS, AES-256\nRecovery, SVG-Captcha", fc="#FFFFFF", ec="#059669", title_bg="#059669", title_size=8.8, body_size=7.6)
    draw_box(ax, 5.4, 2.32, 2.2, 1.05, "FIR & Public Engine", "Multer (3 imgs/5MB),\nAuto-Priority Hook,\nPublic Sync", fc="#FFFFFF", ec="#059669", title_bg="#059669", title_size=8.8, body_size=7.6)
    draw_box(ax, 7.85, 2.32, 2.05, 1.05, "Admin & Tips API", "Stats, User Block,\nTips Voting, Messages", fc="#FFFFFF", ec="#059669", title_bg="#059669", title_size=8.8, body_size=7.6)

    # Data boxes
    draw_box(ax, 0.6, 0.42, 3.05, 0.98, "MongoDB Atlas (Mongoose 9)", "User, Staff, FIRRecord,\nFIRPublicRecord, SafetyTip,\nUserTipVote, UserMessage, Report", fc="#FFFFFF", ec="#D97706", title_bg="#D97706", title_size=8.6, body_size=7.2)
    draw_box(ax, 3.85, 0.42, 2.0, 0.98, "Runtime Config", "server/config/\nsettings.json", fc="#FFFFFF", ec="#D97706", title_bg="#D97706", title_size=8.8, body_size=7.8)
    draw_box(ax, 6.1, 0.42, 1.9, 0.98, "Brevo SMTP", "Nodemailer OTP &\nStatus Alerts", fc="#FFFFFF", ec="#D97706", title_bg="#D97706", title_size=8.8, body_size=7.8)
    draw_box(ax, 8.2, 0.42, 1.7, 0.98, "Media Hosting", "Local /uploads &\nfreeimage.host", fc="#FFFFFF", ec="#D97706", title_bg="#D97706", title_size=8.8, body_size=7.8)

    draw_arrow(ax, (5.25, 4.15), (5.25, 3.82), label="HTTPS / JSON REST", color="#1E293B", label_offset=(1.1, 0.0))
    draw_arrow(ax, (5.25, 2.15), (5.25, 1.82), label="Mongoose ODM / SMTP / HTTP", color="#1E293B", label_offset=(1.35, 0.0))
    save_fig(fig, "fig_3_1_system_architecture.png")


# 3. Figure 3.2: Context-Level Data Flow Diagram (Level 0 DFD)
def make_fig_3_2():
    fig, ax = plt.subplots(figsize=(10, 4.8))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5.0)
    ax.axis('off')
    ax.text(5, 4.7, "Context-Level Data Flow Diagram (Level 0 DFD)",
            ha='center', va='center', fontsize=13, fontweight='bold', color="#0F172A")

    # Central Process
    circle = patches.Circle((5.0, 2.35), 1.15, facecolor="#EFF6FF", edgecolor="#2563EB", linewidth=2.4, zorder=3)
    ax.add_patch(circle)
    ax.text(5.0, 2.35, "0.0\nOnline Crime\nReporting\nSystem\n(OCRS)", ha='center', va='center',
            fontsize=10, fontweight='bold', color="#1E3A8A", zorder=4)

    # External Entities
    draw_box(ax, 0.4, 2.8, 2.0, 1.0, "Citizen / User", "Registration, FIR,\nVotes, Messages", fc="#ECFDF5", ec="#059669", title_bg="#059669", title_size=9.2, body_size=8)
    draw_box(ax, 7.6, 2.8, 2.0, 1.0, "Police Admin", "FIR Review, User\nModeration, Settings", fc="#EEF2FF", ec="#4F46E5", title_bg="#4F46E5", title_size=9.2, body_size=8)
    draw_box(ax, 0.4, 0.6, 2.0, 1.0, "Public Visitor", "Browse Approved\nFIRs & Safety Tips", fc="#FEF3C7", ec="#D97706", title_bg="#D97706", title_size=9.2, body_size=8)
    draw_box(ax, 7.6, 0.6, 2.0, 1.0, "SMTP & Media", "Brevo Email OTP,\nfreeimage.host", fc="#FFF1F2", ec="#E11D48", title_bg="#E11D48", title_size=9.2, body_size=8)

    draw_arrow(ax, (2.42, 3.45), (3.92, 2.85), label="FIR Data, Auth Creds", label_offset=(-0.15, 0.25))
    draw_arrow(ax, (3.85, 2.45), (2.42, 3.05), label="Status, JWT, OTP", label_offset=(0.0, -0.25))

    draw_arrow(ax, (7.58, 3.45), (6.08, 2.85), label="Decisions, Tips, Config", label_offset=(0.15, 0.25))
    draw_arrow(ax, (6.15, 2.45), (7.58, 3.05), label="Stats, Pending FIRs", label_offset=(0.0, -0.25))

    draw_arrow(ax, (2.42, 1.2), (3.95, 1.85), label="Search / Filter", label_offset=(-0.2, 0.2))
    draw_arrow(ax, (4.1, 1.45), (2.42, 0.85), label="Approved Records", label_offset=(0.2, -0.22))

    draw_arrow(ax, (6.05, 1.85), (7.58, 1.2), label="OTP / Evidence", label_offset=(0.15, 0.22))
    draw_arrow(ax, (7.58, 0.85), (5.9, 1.45), label="Delivery / Image URL", label_offset=(-0.1, -0.22))
    save_fig(fig, "fig_3_2_dfd_level0.png")


# 4. Figure 3.3: Level 1 DFD for FIR Filing and Moderation
def make_fig_3_3():
    fig, ax = plt.subplots(figsize=(10.5, 5.6))
    ax.set_xlim(0, 10.5)
    ax.set_ylim(0, 5.8)
    ax.axis('off')
    ax.text(5.25, 5.5, "Level 1 Data Flow Diagram: FIR Filing and Moderation",
            ha='center', va='center', fontsize=13, fontweight='bold', color="#0F172A")

    draw_box(ax, 0.3, 3.7, 1.7, 0.9, "Citizen", "", fc="#ECFDF5", ec="#059669", title_size=9.5)
    draw_box(ax, 8.5, 3.7, 1.7, 0.9, "Police Admin", "", fc="#EEF2FF", ec="#4F46E5", title_size=9.5)

    draw_box(ax, 2.7, 3.55, 2.1, 1.2, "1.0 Validate &\nAuthenticate", "Verify JWT, Settings,\nGeolocation, Date", fc="#EFF6FF", ec="#2563EB", title_bg="#2563EB", title_size=8.8, body_size=7.8)
    draw_box(ax, 5.5, 3.55, 2.2, 1.2, "2.0 Process FIR &\nEvidence", "Auto-Priority Hook,\nMulter + FreeImage", fc="#EFF6FF", ec="#2563EB", title_bg="#2563EB", title_size=8.8, body_size=7.8)
    draw_box(ax, 5.5, 1.4, 2.2, 1.2, "3.0 Moderate &\nPublish", "Update Status, Sync\nPublic DB, Email", fc="#FEF3C7", ec="#D97706", title_bg="#D97706", title_size=8.8, body_size=7.8)

    # Data stores
    draw_box(ax, 2.7, 0.5, 2.1, 0.85, "D1: Users", "User & Staff Auth", fc="#F1F5F9", ec="#475569", title_bg="#475569", title_size=8.8, body_size=7.8)
    draw_box(ax, 5.5, 0.15, 2.2, 0.8, "D2: FIRRecord", "All Filed FIRs", fc="#F1F5F9", ec="#475569", title_bg="#475569", title_size=8.8, body_size=7.8)
    draw_box(ax, 8.3, 1.4, 1.9, 0.95, "D3: FIRPublicRecord", "Approved & Solved", fc="#F1F5F9", ec="#475569", title_bg="#475569", title_size=8.5, body_size=7.6)

    draw_arrow(ax, (2.02, 4.15), (2.68, 4.15), label="FIR Form", label_offset=(0, 0.22))
    draw_arrow(ax, (4.82, 4.15), (5.48, 4.15), label="Validated", label_offset=(0, 0.22))
    draw_arrow(ax, (3.75, 3.53), (3.75, 1.37), label="Check User", label_offset=(-0.65, 0))
    draw_arrow(ax, (6.6, 3.53), (6.6, 2.62), label="Pending FIR", label_offset=(0.7, 0))
    draw_arrow(ax, (8.48, 4.0), (7.72, 2.2), label="Review Decision", label_offset=(0.55, 0.15))
    draw_arrow(ax, (6.6, 1.38), (6.6, 0.97), label="Save", label_offset=(0.38, 0))
    draw_arrow(ax, (7.72, 1.9), (8.28, 1.9), label="Mirror", label_offset=(0, 0.22))
    save_fig(fig, "fig_3_3_dfd_level1.png")


# 5. Figure 3.4: UML Use Case Diagram
def make_fig_3_4():
    fig, ax = plt.subplots(figsize=(10.5, 6.2))
    ax.set_xlim(0, 10.5)
    ax.set_ylim(0, 6.4)
    ax.axis('off')
    ax.text(5.25, 6.1, "UML Use Case Diagram: Actors and System Capabilities",
            ha='center', va='center', fontsize=13, fontweight='bold', color="#0F172A")

    # System boundary
    sys_box = FancyBboxPatch((2.15, 0.3), 6.2, 5.45, boxstyle="round,pad=0.05,rounding_size=0.15",
                             facecolor="#F8FAFC", edgecolor="#1E293B", linewidth=2.0, zorder=1)
    ax.add_patch(sys_box)
    ax.text(5.25, 5.55, "Online Crime Reporting System", ha='center', va='center',
            fontsize=10.5, fontweight='bold', color="#0F172A", zorder=2)

    # Actors
    draw_box(ax, 0.25, 3.9, 1.45, 0.95, "Citizen\n(User)", "Authenticated\nReporter", fc="#ECFDF5", ec="#059669", title_bg="#059669", title_size=9, body_size=7.6)
    draw_box(ax, 0.25, 1.1, 1.45, 0.95, "Public\nVisitor", "Unauthenticated\nBrowser", fc="#FEF3C7", ec="#D97706", title_bg="#D97706", title_size=9, body_size=7.6)
    draw_box(ax, 8.8, 2.6, 1.45, 0.95, "Police\nAdmin", "Staff Moderator", fc="#EEF2FF", ec="#4F46E5", title_bg="#4F46E5", title_size=9, body_size=7.6)

    use_cases = [
        (3.75, 4.95, "Register (OTP) & Login\n(CAPTCHA)"),
        (3.75, 4.25, "Recover Password\n(OTP / Mnemonic)"),
        (3.75, 3.55, "File FIR with Geolocation\n& Evidence"),
        (3.75, 2.85, "Track & Edit Pending FIRs"),
        (3.75, 2.15, "Vote on Safety Tips &\nContact Admin"),
        (3.75, 1.45, "Browse Public Approved\n& Solved FIRs"),
        (6.8, 4.45, "View Live Dashboard\nStatistics"),
        (6.8, 3.65, "Approve / Solve /\nReject FIRs"),
        (6.8, 2.85, "Block or Delete\nUser Accounts"),
        (6.8, 2.05, "Manage Safety Tips\n& Queries"),
        (6.8, 1.25, "Toggle Global\nSystem Settings"),
    ]
    for cx, cy, lbl in use_cases:
        ell = patches.Ellipse((cx, cy), 2.75, 0.56, facecolor="#EFF6FF", edgecolor="#2563EB", linewidth=1.4, zorder=3)
        ax.add_patch(ell)
        ax.text(cx, cy, lbl, ha='center', va='center', fontsize=7.6, fontweight='bold', color="#1E293B", zorder=4)

    # Citizen links
    for cy in [4.95, 4.25, 3.55, 2.85, 2.15]:
        ax.plot([1.72, 2.38], [4.35, cy], color="#059669", lw=1.3, zorder=2)
    # Visitor links
    for cy in [1.45, 2.15]:
        ax.plot([1.72, 2.38], [1.55, cy], color="#D97706", lw=1.3, ls='--', zorder=2)
    # Admin links
    for cy in [4.45, 3.65, 2.85, 2.05, 1.25]:
        ax.plot([8.78, 8.17], [3.05, cy], color="#4F46E5", lw=1.3, zorder=2)

    save_fig(fig, "fig_3_4_use_case.png")


# 6. Figure 3.5: Sequence Diagram for Authenticated FIR Submission and Review
def make_fig_3_5():
    fig, ax = plt.subplots(figsize=(10.5, 5.8))
    ax.set_xlim(0, 10.5)
    ax.set_ylim(0, 6.0)
    ax.axis('off')
    ax.text(5.25, 5.75, "Sequence Diagram: Authenticated FIR Submission and Admin Review",
            ha='center', va='center', fontsize=12.5, fontweight='bold', color="#0F172A")

    lifelines = [
        (1.1, "Citizen UI\n(React)", "#EFF6FF", "#2563EB"),
        (3.3, "Express API\n(firController)", "#ECFDF5", "#059669"),
        (5.6, "MongoDB\n(FIRRecord)", "#FEF3C7", "#D97706"),
        (7.8, "Admin API\n(adminController)", "#EEF2FF", "#4F46E5"),
        (9.5, "Police\nAdmin UI", "#FFF1F2", "#E11D48"),
    ]
    for lx, lbl, fc, ec in lifelines:
        draw_box(ax, lx - 0.72, 4.8, 1.44, 0.65, lbl, fc=fc, ec=ec, title_size=8.2)
        ax.plot([lx, lx], [0.4, 4.8], color="#94A3B8", lw=1.4, ls='--', zorder=1)

    msgs = [
        (1.1, 3.3, 4.3, "1. POST /api/user/fir/file (JWT + FormData + Images)", "#2563EB"),
        (3.3, 3.3, 3.85, "2. Validate JWT, Settings, Geolocation, Multer", "#059669"),
        (3.3, 5.6, 3.4, "3. Save FIRRecord (Pre-validate Priority, Status=Pending)", "#D97706"),
        (5.6, 3.3, 2.95, "4. Return Saved Document + Increment reports_count", "#D97706"),
        (3.3, 1.1, 2.5, "5. 201 Created (FIR Reference ID)", "#2563EB"),
        (9.5, 7.8, 2.05, "6. PUT /api/admin/fir/status/:id (Approved/Solved)", "#4F46E5"),
        (7.8, 5.6, 1.55, "7. Update FIRRecord & Sync FIRPublicRecord", "#D97706"),
        (7.8, 9.5, 1.05, "8. 200 OK + Email Notification Sent to Citizen", "#4F46E5"),
    ]
    for x1, x2, y, lbl, col in msgs:
        if x1 == x2:
            ax.text(x1 + 0.12, y, lbl, ha='left', va='center', fontsize=8, fontweight='bold', color=col,
                    bbox=dict(boxstyle='round,pad=0.2', facecolor='#ECFDF5', edgecolor=col))
        else:
            draw_arrow(ax, (x1, y), (x2, y), label=lbl, color=col, label_offset=(0, 0.18))
    save_fig(fig, "fig_3_5_sequence_auth_fir.png")


# 7. Figure 3.6: Entity-Relationship Diagram
def make_fig_3_6():
    fig, ax = plt.subplots(figsize=(10.5, 6.2))
    ax.set_xlim(0, 10.5)
    ax.set_ylim(0, 6.4)
    ax.axis('off')
    ax.text(5.25, 6.1, "Entity-Relationship Diagram of OCRS MongoDB Collections",
            ha='center', va='center', fontsize=13, fontweight='bold', color="#0F172A")

    entities = [
        (0.3, 3.7, 2.2, 2.0, "User", "PK _id\nfull_name, email (UQ)\naadhaar_number (UQ)\nphone_number, role\nstatus, failed_attempts", "#EFF6FF", "#2563EB"),
        (3.9, 3.7, 2.4, 2.0, "FIRRecord", "PK _id | FK user_id\ntitle, category, priority\nincident_date, city\nstatus, admin_review\nimages[0..3]", "#ECFDF5", "#059669"),
        (7.8, 3.9, 2.4, 1.75, "FIRPublicRecord", "PK _id | FK fir_id\ncity, category\nincident_datetime\nstatus, description", "#FEF3C7", "#D97706"),
        (0.3, 0.5, 2.2, 1.85, "SafetyTip", "PK _id\ntitle, category\nshort_description\ncontent, likes_count", "#EEF2FF", "#4F46E5"),
        (3.9, 0.5, 2.4, 1.85, "UserTipVote", "PK _id\nFK user_id (UQ pair)\nFK tip_id (UQ pair)\nvote_type (like/dislike)", "#FFF1F2", "#E11D48"),
        (7.8, 0.5, 2.4, 1.85, "Report & Message", "Report: reporter_id,\nuser_id, fir_id, reason\nUserMessage: user_id,\nsubject, status", "#F0FDFA", "#0D9488"),
    ]
    for x, y, w, h, t, b, fc, ec in entities:
        draw_box(ax, x, y, w, h, t, b, fc=fc, ec=ec, title_bg=ec, title_size=9.2, body_size=7.6)

    draw_arrow(ax, (2.52, 4.7), (3.88, 4.7), label="1 : N", label_offset=(0, 0.18))
    draw_arrow(ax, (6.32, 4.75), (7.78, 4.75), label="1 : 0..1", label_offset=(0, 0.18))
    draw_arrow(ax, (1.4, 3.68), (4.4, 2.38), label="1 : N", label_offset=(-0.3, 0.15))
    draw_arrow(ax, (2.52, 1.4), (3.88, 1.4), label="1 : N", label_offset=(0, 0.18))
    draw_arrow(ax, (5.8, 3.68), (8.6, 2.38), label="0..1 : N", label_offset=(0.35, 0.15))
    save_fig(fig, "fig_3_6_er_diagram.png")


# 8. Figure 4.1: Project Development Schedule and Gantt Chart
def make_fig_4_1():
    fig, ax = plt.subplots(figsize=(10, 4.8))
    tasks = [
        "1. Requirement Gathering & SRS",
        "2. Architecture & Schema Design",
        "3. Auth, OTP, Captcha & Recovery",
        "4. Citizen FIR & Evidence Module",
        "5. Admin Moderation & Settings",
        "6. Safety Tips, Messages & UI",
        "7. Testing, Bug Fixes & Docs"
    ]
    starts = [1, 2.5, 4, 6, 8, 9.5, 11]
    durations = [2, 2, 2.5, 2.5, 2, 2, 1.5]
    colors = ["#2563EB", "#4F46E5", "#059669", "#0D9488", "#D97706", "#EA580C", "#E11D48"]

    y_pos = list(range(len(tasks)))[::-1]
    for y, s, d, c in zip(y_pos, starts, durations, colors):
        ax.barh(y, d, left=s, height=0.55, color=c, edgecolor="#0F172A", linewidth=0.8, alpha=0.9)
        ax.text(s + d / 2, y, f"W{s:g}–W{s+d:g}", ha='center', va='center',
                color='white', fontsize=8.5, fontweight='bold')

    ax.set_yticks(y_pos)
    ax.set_yticklabels(tasks, fontsize=9.5, fontweight='bold', color="#1E293B")
    ax.set_xticks(range(1, 14))
    ax.set_xticklabels([f"Wk {w}" for w in range(1, 14)], fontsize=8.5)
    ax.set_xlim(0.5, 13.2)
    ax.grid(axis='x', linestyle='--', alpha=0.5, color="#CBD5E1")
    ax.set_axisbelow(True)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.set_title("Project Development Schedule and Gantt Chart (12-Week Plan)",
                 fontsize=12.5, fontweight='bold', color="#0F172A", pad=12)
    save_fig(fig, "fig_4_1_gantt_schedule.png")


# 9. Screenshot Placeholder Boxes (5.8 in x 3.6 in)
def make_placeholder(filename, screen_title, subtitle):
    fig, ax = plt.subplots(figsize=(5.8, 3.6))
    ax.set_xlim(0, 5.8)
    ax.set_ylim(0, 3.6)
    ax.axis('off')

    bg = FancyBboxPatch((0.12, 0.12), 5.56, 3.36, boxstyle="round,pad=0.02,rounding_size=0.12",
                        facecolor="#F8FAFC", edgecolor="#64748B", linewidth=2.0, linestyle='--')
    ax.add_patch(bg)
    ax.text(2.9, 2.25, "[INSERT PROJECT SCREENSHOT HERE]", ha='center', va='center',
            fontsize=13, fontweight='bold', color="#334155")
    ax.text(2.9, 1.65, screen_title, ha='center', va='center',
            fontsize=11.5, fontweight='bold', color="#0F172A")
    ax.text(2.9, 1.15, subtitle, ha='center', va='center',
            fontsize=9.2, color="#475569")
    ax.text(2.9, 0.45, "Right-click -> Change Picture (or press Delete and paste screenshot)",
            ha='center', va='center', fontsize=8.2, style='italic', color="#64748B")
    save_fig(fig, filename, dpi=200)


if __name__ == "__main__":
    make_fig_2_1()
    make_fig_3_1()
    make_fig_3_2()
    make_fig_3_3()
    make_fig_3_4()
    make_fig_3_5()
    make_fig_3_6()
    make_fig_4_1()
    make_placeholder("fig_5_1_placeholder_login.png", "Citizen Login & CAPTCHA Verification", "Route: /  |  Components: Login.jsx, Captcha.jsx")
    make_placeholder("fig_5_2_placeholder_file_fir.png", "Online FIR Filing & Evidence Upload", "Route: /user/fir/file-fir  |  Component: FileFIR.jsx")
    make_placeholder("fig_5_3_placeholder_admin_dash.png", "Police Administrator Statistics Dashboard", "Route: /admin/dashboard  |  Component: Dashboard.jsx")
    make_placeholder("fig_5_4_placeholder_public_db.png", "Public Approved & Solved FIR Records", "Route: /user/fir/fir-records  |  Component: FIRRecords.jsx")
