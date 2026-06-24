# NAAN MUDHALVAN ARTS INTERNSHIP PROGRAM 2026

## Frontend Web Development using React - Project Submission

**STUDENT NAME:** Vimal  
**YEAR:** 3rd Year - 2026-2027  
**COLLEGE CODE:** bru5j  
**COLLEGE NAME:** Kaypeeyes College of Arts and Science  
**DEPARTMENT:** BCA  
**SEMESTER:** 5th Semester  
**ROLL NO:** 2422j1266  
**NMID:** 8f3a75b2d0a9b15b3d34a809da44b1d7@nm2026.in  
**DATE:** 24-06-2026  
**TITLE:** College Assignment Submission Tracker  
**GITHUB LINK:** https://github.com/vimal-v-2006/college-assignment-submission-tracker

---

## 1. ABSTRACT

The College Assignment Submission Tracker is a React-based web application created to help college departments manage assignment submission records across multiple subjects. The application allows faculty to add assignments, update submission status, filter assignments by subject, and view a dashboard summary of submitted, pending, and late assignments. It provides a clean and responsive interface that makes assignment tracking faster, more organized, and easier to understand.

## 2. PROBLEM STATEMENT

In many college departments, assignment submission details are maintained manually using notebooks, spreadsheets, or scattered messages. This makes it difficult for faculty members to quickly identify which assignments are submitted, pending, or late. Manual tracking can also lead to errors and delays when handling multiple subjects. The project solves this problem by providing a simple digital dashboard to manage assignment details and monitor submission status efficiently.

## 3. OBJECTIVES

- To create a React application for tracking college assignment submissions.
- To allow users to add assignments with title, subject, due date, and status.
- To display assignment counts for Submitted, Pending, and Late categories.
- To provide subject-wise filtering for easy record viewing.
- To allow faculty to update the submission status of each assignment.
- To build a user-friendly and responsive dashboard using React concepts.

## 4. PROJECT SCOPE

The project includes assignment creation, submission status management, subject filtering, dashboard summary cards, record deletion, demo data reset, and browser-based local storage. The application is suitable for small departments or internship-level demonstrations.

Future enhancements can include user login, backend database storage, student-wise submission tracking, faculty roles, export to PDF/Excel, notifications for due dates, and integration with a college learning management system.

## 5. TECHNOLOGIES USED

- **React:** Used for building the component-based user interface.
- **Vite:** Used as the frontend development and build tool.
- **JavaScript ES6+:** Used for application logic, state updates, and array operations.
- **HTML5:** Used for semantic structure.
- **CSS3:** Used for responsive layout, cards, forms, and dashboard styling.
- **LocalStorage:** Used to store assignment records in the browser.
- **npm:** Used for package management and running project scripts.

## 6. APPLICATION FLOW

1. The user opens the College Assignment Submission Tracker dashboard.
2. The dashboard displays total assignment count and separate counts for Submitted, Pending, and Late assignments.
3. The user enters assignment details such as assignment title, subject, due date, and initial status.
4. After clicking the Add Assignment button, the new assignment is added to the dashboard list.
5. The user can filter assignments by subject using the filter dropdown.
6. The user can update the status of each assignment using the status dropdown.
7. If an assignment is pending and the due date has already passed, the system treats it as Late.
8. The user can delete unwanted assignment records or reset the demo data.

## 7. KEY REACT CONCEPTS USED

- **Components:** The complete UI is built as a React component in `App.jsx`.
- **useState Hook:** Used to manage assignment records, form input values, and selected subject filter.
- **useEffect Hook:** Used to save assignment data to LocalStorage whenever records change.
- **useMemo Hook:** Used to calculate filtered assignments, subject lists, and dashboard summary efficiently.
- **Event Handling:** Used for form submission, input changes, status updates, delete actions, and reset actions.
- **Conditional Rendering:** Used to show an empty-state message when no assignment matches the selected filter.
- **List Rendering:** Used to display multiple assignment records dynamically using `map()`.
- **Controlled Inputs:** Form fields and dropdowns are controlled by React state.

## 8. EXPECTED OUTPUT

The final output is a responsive React web application with:

- A hero section showing the project title and total assignment count.
- Dashboard cards showing Submitted, Pending, and Late counts.
- Add Assignment form with title, subject, due date, and status fields.
- Assignment dashboard list with status update dropdowns.
- Subject filter dropdown.
- Delete and reset demo data options.

Screenshot path included with the project:

```text
project/assignment-submission-tracker/screenshots/dashboard.png
```

## 9. CHALLENGES FACED

One challenge was maintaining correct assignment counts while records were being added, filtered, updated, or deleted. This was solved by calculating dashboard counts from the current assignment state using React logic. Another challenge was identifying late assignments correctly. This was handled by checking the due date and automatically treating pending assignments with past due dates as late. Designing a clean layout that works on both desktop and smaller screens was also handled using responsive CSS.

## 10. LEARNING OUTCOMES

Through this project, I learned how to create a React application using Vite, manage state using React hooks, handle form inputs, render lists dynamically, apply filters, use LocalStorage for browser persistence, and design a responsive dashboard. I also gained practical experience in building a real-world frontend application from a problem statement and preparing it for submission.

## 11. CONCLUSION

The College Assignment Submission Tracker successfully solves the problem of manually tracking assignment submissions by providing a simple, organized, and interactive dashboard. Faculty can add assignments, monitor submitted, pending, and late work, and filter records subject-wise. The project demonstrates practical usage of React concepts and provides a strong foundation for building larger academic management systems in the future.
