"""Génère specifications/uml/Cas_Deploiement_4.svg (4 cas : SaaS / On-prem x audit interne / cabinet)."""
import sys
from xml.sax.saxutils import escape

OUT = sys.argv[1]
W, H = 1540, 1150
F = "Segoe UI, Arial, sans-serif"
o = []

def t(x, y, s, size=12, w="normal", fill="#1F2937", anchor="start", italic=False):
    st = ' font-style="italic"' if italic else ""
    o.append(f'<text x="{x}" y="{y}" font-family="{F}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}"{st}>{escape(s)}</text>')

def r(x, y, w, h, fill="#fff", stroke="#1F3864", sw=1.2, rx=6, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')

ROLE = {
    "MM": ("#1F3864", "MISSION_MANAGER"),
    "AUD": ("#2E75B6", "MISSION_AUDITOR"),
    "CTB": ("#C55A11", "MISSION_CONTRIBUTOR"),
    "RDR": ("#7F7F7F", "MISSION_READER"),
}

def chip(x, y, code, who):
    col, _ = ROLE[code]
    r(x, y, 34, 17, fill=col, stroke=col, rx=8)
    t(x + 17, y + 12.5, code, 10, "bold", "#fff", "middle")
    t(x + 40, y + 12.5, who, 11)

def db(x, y, label1, label2):
    o.append(f'<ellipse cx="{x+22}" cy="{y+6}" rx="22" ry="6" fill="#E2EFDA" stroke="#548235"/>')
    o.append(f'<path d="M{x} {y+6} v26 a22 6 0 0 0 44 0 v-26" fill="#E2EFDA" stroke="#548235"/>')
    o.append(f'<ellipse cx="{x+22}" cy="{y+6}" rx="22" ry="6" fill="#E2EFDA" stroke="#548235"/>')
    t(x + 22, y + 52, label1, 10, "bold", "#385723", "middle")
    t(x + 22, y + 64, label2, 10, "normal", "#385723", "middle")

def pill(x, y, w, text, col):
    r(x, y, w, 22, fill=col, stroke=col, rx=11)
    t(x + w / 2, y + 15, text, 11, "bold", "#fff", "middle")

def campaign(x, y, w, h, title, rows):
    r(x, y, w, h, fill="#F7F9FC", stroke="#8EA9DB", rx=5)
    t(x + 8, y + 16, title, 11, "bold", "#1F3864")
    yy = y + 24
    for code, who in rows:
        chip(x + 8, yy, code, who)
        yy += 21

def cell(x, y, saas, firm, name, host_title, host_sub, caption):
    cw, ch = 660, 470
    # bandeau hébergeur / PLATFORM_ADMIN
    hf, hs = ("#DEEAF6", "#1F3864") if saas else ("#FFF2CC", "#BF9000")
    r(x, y, cw, 50, fill=hf, stroke=hs, rx=6)
    pill(x + 10, y + 14, 140, "PLATFORM_ADMIN", "#3A3A3A")
    t(x + 160, y + 22, host_title, 12, "bold", "#1F2937")
    t(x + 160, y + 39, host_sub, 11, "normal", "#374151")
    # instances fantômes (SaaS : une instance par client SaaS)
    ix, iy, iw, ih = x + 14, y + 66, cw - 40, 340
    if saas:
        r(ix + 16, iy + 14, iw, ih, fill="#F3F4F6", stroke="#9CA3AF", dash="6 4")
        r(ix + 8, iy + 7, iw, ih, fill="#F9FAFB", stroke="#9CA3AF", dash="6 4")
    r(ix, iy, iw, ih, fill="#FFFFFF", stroke="#1F3864", sw=1.6, dash="8 4")
    t(ix + 14, iy + 22, f"AUDIT_ORG — {name}", 14, "bold", "#1F3864")
    t(ix + 14, iy + 38, "Instance dédiée (modèle Silo) : comptes uniques à cette AUDIT_ORG", 10.5, "normal", "#4B5563", italic=True)
    db(ix + iw - 70, iy + 8, "Base dédiée", "comptes + preuves")
    pill(ix + 14, iy + 48, 190, "ORGANIZATION_ADMIN (1)", "#548235")
    t(ix + 212, iy + 63, "crée les CLIENT_ORG, les comptes, les campagnes", 10.5, "normal", "#374151")
    t(ix + 212, iy + 76, "et nomme leurs MISSION_MANAGER", 10.5, "normal", "#374151")
    cy = iy + 92
    if not firm:
        cx, cww = ix + 14, iw - 28
        r(cx, cy, cww, 236, fill="#FFFBF5", stroke="#C55A11", sw=1.3, rx=6)
        t(cx + 10, cy + 18, f"CLIENT_ORG — {name} (elle-même : auditeur = audité)", 12, "bold", "#833C0B")
        half = (cww - 30) / 2
        campaign(cx + 10, cy + 28, half, 198, "Campagne PCI DSS v4.0.1", [
            ("MM", "Resp. conformité"), ("MM", "RSSI  (2 managers : OU)"),
            ("AUD", "RSSI  (cumul de rôles)"), ("AUD", "Auditeur interne"),
            ("CTB", "Équipe système"), ("CTB", "Équipe réseau"), ("RDR", "Direction générale")])
        campaign(cx + 20 + half, cy + 28, half, 198, "Campagne GIE Monétique", [
            ("MM", "Auditeur interne"), ("AUD", "Resp. conformité"),
            ("CTB", "Équipe monétique"), ("RDR", "Comité des risques")])
        t(cx + 30 + half, cy + 150, "Rôles propres à chaque campagne :", 10.5, "normal", "#4B5563", italic=True)
        t(cx + 30 + half, cy + 164, "manager ici, auditeur là.", 10.5, "normal", "#4B5563", italic=True)
    else:
        n, gap = 3, 10
        cww = (iw - 28 - gap * (n - 1)) / n
        clients = [
            ("Client A (banque)", [("Campagne PCI DSS", [("MM", "Chef de mission"), ("AUD", "Consultant 1"), ("AUD", "Consultant 2"), ("CTB", "IT client A"), ("RDR", "Direction A")])]),
            ("Client B (paiement)", [("Campagne GIE", [("MM", "Chef de mission"), ("AUD", "Consultant 2"), ("CTB", "IT client B"), ("RDR", "Direction B")])]),
            ("Client C …", [("Campagne PCI DSS", [("MM", "Associé"), ("MM", "Chef de mission"), ("AUD", "Consultant 1"), ("CTB", "IT client C")])]),
        ]
        for i, (cname, camps) in enumerate(clients):
            cx = ix + 14 + i * (cww + gap)
            r(cx, cy, cww, 236, fill="#FFFBF5", stroke="#C55A11", sw=1.3, rx=6)
            t(cx + 8, cy + 18, "CLIENT_ORG", 10.5, "bold", "#833C0B")
            t(cx + 8, cy + 32, cname, 12, "bold", "#833C0B")
            for title, rows in camps:
                campaign(cx + 8, cy + 42, cww - 16, 184, title, rows)
    # légende de la cellule
    for k, line in enumerate(caption):
        t(x + 14, y + 432 + k * 16, line, 11.5, "normal", "#1F2937")

# fond + titre
o.append(f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>')
t(W / 2, 36, "Nostra — les 4 cas d'utilisation de la plateforme", 22, "bold", "#1F3864", "middle")
t(W / 2, 60, "Même logiciel, même modèle : PLATFORM_ADMIN → AUDIT_ORG (1 ORGANIZATION_ADMIN) → CLIENT_ORG → Campagnes → rôles de mission",
  13, "normal", "#4B5563", "middle")

X1, X2, Y1, Y2 = 200, 870, 120, 610
# en-têtes colonnes
for x, lab, sub, col in [(X1, "SaaS", "hébergé par MNA (éditeur) — une instance AUDIT_ORG par client SaaS", "#1F3864"),
                         (X2, "On-premise", "installé sur les serveurs du client (souveraineté, loi 18-07)", "#7F6000")]:
    t(x + 330, 92, lab, 18, "bold", col, "middle")
    t(x + 330, 110, sub, 11.5, "normal", "#4B5563", "middle")
# en-têtes lignes (texte vertical)
for y, lab, sub in [(Y1, "Audit interne", "1 CLIENT_ORG : elle-même"), (Y2, "Cabinet d'audit", "1 CLIENT_ORG par client audité")]:
    cy = y + 235
    o.append(f'<rect x="20" y="{y}" width="160" height="470" rx="8" fill="#F2F2F2" stroke="#BFBFBF"/>')
    t(100, cy - 6, lab, 17, "bold", "#1F3864", "middle")
    t(100, cy + 14, sub, 11, "normal", "#4B5563", "middle")

cell(X1, Y1, True, False, "Entreprise X",
     "Infrastructure MNA — PLATFORM_ADMIN = équipe MNA",
     "crée l'instance de X et nomme son ORGANIZATION_ADMIN",
     ["① SaaS · audit interne : l'entreprise s'audite elle-même ; ses employés tiennent",
      "tous les rôles de mission. Elle peut ajouter d'autres CLIENT_ORG (filiales) si besoin."])
cell(X2, Y1, False, False, "Banque Z",
     "Serveurs de Z — PLATFORM_ADMIN = DSI de Z",
     "installation initiale par MNA, puis administration par Z",
     ["③ On-prem · audit interne : même organisation qu'en ①, mais l'instance et la",
      "base tournent chez Z ; MNA n'y a aucun accès sauf compte créé par Z."])
cell(X1, Y2, True, True, "Cabinet Y",
     "Infrastructure MNA — PLATFORM_ADMIN = équipe MNA",
     "crée l'instance du cabinet Y et nomme son ORGANIZATION_ADMIN",
     ["② SaaS · cabinet d'audit : Y audite ses clients. Le personnel du client reçoit un compte",
      "dans l'AUDIT_ORG de Y, enrôlé sur son seul CLIENT_ORG (contributeur, lecteur)."])
cell(X2, Y2, False, True, "Cabinet W (ex. MNA)",
     "Serveurs du cabinet — PLATFORM_ADMIN = IT du cabinet",
     "le cabinet héberge sa propre instance",
     ["④ On-prem · cabinet d'audit : même organisation qu'en ②, hébergée par le cabinet",
      "(c'est le cas de MNA pour ses propres missions)."])

# légende globale
ly = 1100
t(20, ly, "Légende :", 12, "bold")
x = 100
for code in ["MM", "AUD", "CTB", "RDR"]:
    col, full = ROLE[code]
    r(x, ly - 12, 34, 17, fill=col, stroke=col, rx=8)
    t(x + 17, ly + 0.5, code, 10, "bold", "#fff", "middle")
    t(x + 40, ly, full, 11)
    x += 190
r(x, ly - 13, 40, 18, fill="#fff", stroke="#1F3864", dash="8 4", sw=1.6)
t(x + 48, ly, "frontière d'instance (base isolée)", 11)
t(20, ly + 26, "Un même compte peut cumuler plusieurs rôles et appartenir à plusieurs CLIENT_ORG et campagnes ; un rôle ne vaut que dans sa campagne. "
  "Avancer l'état d'une campagne exige la validation d'au moins un de ses MISSION_MANAGER (OU).", 11, "normal", "#4B5563", italic=True)

svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + "".join(o) + "</svg>"
open(OUT, "w", encoding="utf-8").write(svg)
print("ok", OUT)
