from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm

def create_police_form(filename):
    c = canvas.Canvas(filename, pagesize=A4)
    width, height = A4

    # Title
    c.setFont("Helvetica-Bold", 14)
    c.drawCentredString(width/2, height-50, "Karnataka Police")
    c.setFont("Helvetica-Bold", 12)
    c.drawCentredString(width/2, height-70, "Information on Domestic Help/Tenant/Employee")

    # --- Employer Section ---
    c.setFont("Helvetica-Bold", 11)
    c.drawString(50, height-100, "Particulars of Employer/Landlord")

    # Outer box
    c.rect(40, height-270, 380, 160)

    # Inside boxes
    c.line(40, height-130, 420, height-130)
    c.line(40, height-160, 420, height-160)
    c.line(40, height-190, 420, height-190)
    c.line(150, height-190, 150, height-270)
    c.line(150, height-220, 150, height-190)
    c.line(150, height-250, 150, height-220)

    # Labels
    c.setFont("Helvetica", 10)
    c.drawString(45, height-120, "1. Sector/Village/Colony/Society")
    c.drawString(45, height-150, "2. Plot no / Flat no./ House no./ Street no./ Police Station")
    c.drawString(45, height-180, "3. Name and Father's name of Employer/Landlord with Mobile No")
    c.drawString(50, height-205, "i) Name of Landlord/Employer")
    c.drawString(50, height-235, "ii) Father's Name")
    c.drawString(50, height-265, "iii) Contact No.")

    # --- Photo & Signature ---
    c.rect(440, height-200, 120, 120)  # Photo box
    c.drawCentredString(500, height-215, "Passport size photo")
    c.rect(440, height-270, 120, 50)   # Signature box
    c.drawCentredString(500, height-285, "Signature")

    # --- Employee Section ---
    c.setFont("Helvetica-Bold", 11)
    c.drawString(50, height-300, "Particulars of Employee/Tenant/Domestic Help")

    # Outer box
    c.rect(40, height-470, 520, 160)

    # Horizontal lines
    c.line(40, height-330, 560, height-330)
    c.line(40, height-360, 560, height-360)
    c.line(40, height-390, 560, height-390)
    c.line(40, height-420, 560, height-420)

    # Vertical lines
    c.line(300, height-470, 300, height-330)
    c.line(400, height-360, 400, height-330)
    c.line(400, height-390, 400, height-360)

    # Labels
    c.setFont("Helvetica", 10)
    c.drawString(45, height-320, "Full Name")
    c.drawString(310, height-320, "Alias")
    c.drawString(45, height-350, "Phone No.")
    c.drawString(45, height-380, "Father's Name")
    c.drawString(45, height-410, "Spouse Name")
    c.drawString(310, height-410, "Occupation")
    c.drawString(45, height-440, "Nationality")
    c.drawString(310, height-440, "Age")
    c.drawString(45, height-465, "Gender")
    c.drawString(310, height-465, "Caste")

    # --- Permanent Address Section ---
    c.setFont("Helvetica-Bold", 11)
    c.drawString(50, height-500, "Permanent Address")

    # Outer box
    c.rect(40, height-680, 520, 160)

    # Horizontal lines
    c.line(40, height-530, 560, height-530)
    c.line(40, height-560, 560, height-560)
    c.line(40, height-590, 560, height-590)
    c.line(40, height-620, 560, height-620)
    c.line(40, height-650, 560, height-650)

    # Labels
    c.setFont("Helvetica", 10)
    c.drawString(45, height-520, "Full Address")
    c.drawString(45, height-550, "Police Station")
    c.drawString(45, height-580, "Landline/Mobile No")
    c.drawString(45, height-610, "Proof of Identity (Voter Card/Driving License/Ration Card etc.)")
    c.drawString(45, height-640, "Two References from Native Place (Name, Address & Ph No.)")
    c.drawString(60, height-670, "1.")
    c.drawString(60, height-695, "2.")

    c.save()

create_police_form("police_form.pdf")

