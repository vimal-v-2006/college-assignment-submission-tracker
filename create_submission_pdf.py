from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    Image,
    PageBreak,
    KeepTogether,
)

OUTPUT = 'College_Assignment_Submission_Tracker_Submission.pdf'
SCREENSHOT = 'project/assignment-submission-tracker/screenshots/dashboard.png'
GITHUB = 'https://github.com/vimal-v-2006/college-assignment-submission-tracker'

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(
    name='TitleCenter',
    parent=styles['Title'],
    alignment=TA_CENTER,
    fontName='Helvetica-Bold',
    fontSize=17,
    leading=22,
    textColor=colors.HexColor('#0f172a'),
    spaceAfter=8,
))
styles.add(ParagraphStyle(
    name='SubtitleCenter',
    parent=styles['Heading2'],
    alignment=TA_CENTER,
    fontName='Helvetica-Bold',
    fontSize=13,
    leading=18,
    textColor=colors.HexColor('#1d4ed8'),
    spaceAfter=14,
))
styles.add(ParagraphStyle(
    name='SectionHeading',
    parent=styles['Heading2'],
    fontName='Helvetica-Bold',
    fontSize=12.5,
    leading=15,
    textColor=colors.HexColor('#1e3a8a'),
    spaceBefore=12,
    spaceAfter=6,
))
styles.add(ParagraphStyle(
    name='BodyTextClean',
    parent=styles['BodyText'],
    fontName='Helvetica',
    fontSize=10.2,
    leading=15,
    alignment=TA_LEFT,
    spaceAfter=7,
))
styles.add(ParagraphStyle(
    name='BulletClean',
    parent=styles['BodyText'],
    fontName='Helvetica',
    fontSize=10.2,
    leading=14,
    leftIndent=14,
    bulletIndent=5,
    spaceAfter=4,
))

story = []

def p(text, style='BodyTextClean'):
    story.append(Paragraph(text, styles[style]))

def heading(number, title):
    story.append(Paragraph(f'{number}. {title}', styles['SectionHeading']))

def bullets(items):
    for item in items:
        story.append(Paragraph(item, styles['BulletClean'], bulletText='•'))

story.append(Paragraph('NAAN MUDHALVAN ARTS INTERNSHIP PROGRAM 2026', styles['TitleCenter']))
story.append(Paragraph('Frontend Web Development using React', styles['SubtitleCenter']))
story.append(Paragraph('Project Submission Template', styles['SubtitleCenter']))

student_rows = [
    ['STUDENT NAME', 'Vimal'],
    ['YEAR', '3rd Year - 2026-2027'],
    ['COLLEGE CODE', 'bru5j'],
    ['COLLEGE NAME', 'Kaypeeyes College of Arts and Science'],
    ['DEPARTMENT', 'BCA'],
    ['SEMESTER', '5th Semester'],
    ['ROLL NO', '2422j1266'],
    ['NMID', '8f3a75b2d0a9b15b3d34a809da44b1d7@nm2026.in'],
    ['DATE', '24-06-2026'],
    ['TITLE', 'College Assignment Submission Tracker'],
    ['GITHUB LINK', GITHUB],
]

table = Table(student_rows, colWidths=[1.65 * inch, 4.85 * inch])
table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#eff6ff')),
    ('TEXTCOLOR', (0, 0), (0, -1), colors.HexColor('#1e3a8a')),
    ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
    ('FONTNAME', (1, 0), (1, -1), 'Helvetica'),
    ('FONTSIZE', (0, 0), (-1, -1), 9.3),
    ('LEADING', (0, 0), (-1, -1), 12),
    ('GRID', (0, 0), (-1, -1), 0.35, colors.HexColor('#cbd5e1')),
    ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ('LEFTPADDING', (0, 0), (-1, -1), 7),
    ('RIGHTPADDING', (0, 0), (-1, -1), 7),
    ('TOPPADDING', (0, 0), (-1, -1), 6),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
]))
story.append(table)
story.append(Spacer(1, 10))

heading(1, 'ABSTRACT')
p('The College Assignment Submission Tracker is a React-based web application created to help college departments manage assignment submission records across multiple subjects. The application allows faculty to add assignments, update submission status, filter assignments by subject, and view a dashboard summary of submitted, pending, and late assignments. It provides a clean and responsive interface that makes assignment tracking faster, more organized, and easier to understand.')

heading(2, 'PROBLEM STATEMENT')
p('In many college departments, assignment submission details are maintained manually using notebooks, spreadsheets, or scattered messages. This makes it difficult for faculty members to quickly identify which assignments are submitted, pending, or late. Manual tracking can also lead to errors and delays when handling multiple subjects. The project solves this problem by providing a simple digital dashboard to manage assignment details and monitor submission status efficiently.')

heading(3, 'OBJECTIVES')
bullets([
    'To create a React application for tracking college assignment submissions.',
    'To allow users to add assignments with title, subject, due date, and status.',
    'To display assignment counts for Submitted, Pending, and Late categories.',
    'To provide subject-wise filtering for easy record viewing.',
    'To allow faculty to update the submission status of each assignment.',
    'To build a user-friendly and responsive dashboard using React concepts.',
])

heading(4, 'PROJECT SCOPE')
p('The project includes assignment creation, submission status management, subject filtering, dashboard summary cards, record deletion, demo data reset, and browser-based local storage. The application is suitable for small departments or internship-level demonstrations.')
p('Future enhancements can include user login, backend database storage, student-wise submission tracking, faculty roles, export to PDF/Excel, notifications for due dates, and integration with a college learning management system.')

heading(5, 'TECHNOLOGIES USED')
bullets([
    '<b>React:</b> Used for building the component-based user interface.',
    '<b>Vite:</b> Used as the frontend development and build tool.',
    '<b>JavaScript ES6+:</b> Used for application logic, state updates, and array operations.',
    '<b>HTML5:</b> Used for semantic structure.',
    '<b>CSS3:</b> Used for responsive layout, cards, forms, and dashboard styling.',
    '<b>LocalStorage:</b> Used to store assignment records in the browser.',
    '<b>npm:</b> Used for package management and running project scripts.',
])

heading(6, 'APPLICATION FLOW')
bullets([
    'The user opens the College Assignment Submission Tracker dashboard.',
    'The dashboard displays total assignment count and separate counts for Submitted, Pending, and Late assignments.',
    'The user enters assignment details such as assignment title, subject, due date, and initial status.',
    'After clicking the Add Assignment button, the new assignment is added to the dashboard list.',
    'The user can filter assignments by subject using the filter dropdown.',
    'The user can update the status of each assignment using the status dropdown.',
    'If an assignment is pending and the due date has already passed, the system treats it as Late.',
    'The user can delete unwanted assignment records or reset the demo data.',
])

heading(7, 'KEY REACT CONCEPTS USED')
bullets([
    '<b>Components:</b> The complete UI is built as a React component in App.jsx.',
    '<b>useState Hook:</b> Used to manage assignment records, form input values, and selected subject filter.',
    '<b>useEffect Hook:</b> Used to save assignment data to LocalStorage whenever records change.',
    '<b>useMemo Hook:</b> Used to calculate filtered assignments, subject lists, and dashboard summary efficiently.',
    '<b>Event Handling:</b> Used for form submission, input changes, status updates, delete actions, and reset actions.',
    '<b>Conditional Rendering:</b> Used to show an empty-state message when no assignment matches the selected filter.',
    '<b>List Rendering:</b> Used to display multiple assignment records dynamically using map().',
    '<b>Controlled Inputs:</b> Form fields and dropdowns are controlled by React state.',
])

heading(8, 'EXPECTED OUTPUT')
p('The final output is a responsive React web application with a hero section, dashboard cards, add assignment form, subject filter, assignment list, status update controls, delete option, and reset demo data option.')
story.append(Spacer(1, 6))
story.append(Image(SCREENSHOT, width=6.65 * inch, height=5.7 * inch))
p('Screenshot: College Assignment Submission Tracker dashboard.', 'BodyTextClean')

heading(9, 'CHALLENGES FACED')
p('One challenge was maintaining correct assignment counts while records were being added, filtered, updated, or deleted. This was solved by calculating dashboard counts from the current assignment state using React logic. Another challenge was identifying late assignments correctly. This was handled by checking the due date and automatically treating pending assignments with past due dates as late. Designing a clean layout that works on both desktop and smaller screens was also handled using responsive CSS.')

heading(10, 'LEARNING OUTCOMES')
p('Through this project, I learned how to create a React application using Vite, manage state using React hooks, handle form inputs, render lists dynamically, apply filters, use LocalStorage for browser persistence, and design a responsive dashboard. I also gained practical experience in building a real-world frontend application from a problem statement and preparing it for submission.')

heading(11, 'CONCLUSION')
p('The College Assignment Submission Tracker successfully solves the problem of manually tracking assignment submissions by providing a simple, organized, and interactive dashboard. Faculty can add assignments, monitor submitted, pending, and late work, and filter records subject-wise. The project demonstrates practical usage of React concepts and provides a strong foundation for building larger academic management systems in the future.')


def add_page_number(canvas, doc):
    canvas.saveState()
    canvas.setFont('Helvetica', 8)
    canvas.setFillColor(colors.HexColor('#64748b'))
    canvas.drawRightString(A4[0] - 0.55 * inch, 0.35 * inch, f'Page {doc.page}')
    canvas.restoreState()


doc = SimpleDocTemplate(
    OUTPUT,
    pagesize=A4,
    rightMargin=0.55 * inch,
    leftMargin=0.55 * inch,
    topMargin=0.55 * inch,
    bottomMargin=0.55 * inch,
)
doc.build(story, onFirstPage=add_page_number, onLaterPages=add_page_number)
print(OUTPUT)
