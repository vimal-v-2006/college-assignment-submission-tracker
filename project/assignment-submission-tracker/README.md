# College Assignment Submission Tracker

React internship project for the **Project-Based React Development & Career Readiness** assignment.

## Project Chosen

**1. College Assignment Submission Tracker**

A college department struggles to track assignment submissions across multiple subjects. Faculty need a dashboard to view submitted, pending, and late assignments.

## Key Features Implemented

- Add assignment with title, subject, due date, and submission status
- Mark assignment status as Submitted, Pending, or Late
- Auto-convert pending assignments with past due dates into Late
- Filter assignment records by subject
- Dashboard summary showing Submitted, Pending, and Late counts
- Delete assignment records
- Reset demo data
- LocalStorage persistence for browser data
- Responsive UI for desktop and smaller screens

## Technologies Used

- React
- Vite
- JavaScript ES6+
- HTML5
- CSS3
- LocalStorage

## Folder Notes

The original question PDF and submission template PDF are stored in:

```text
../../source-pdfs/
```

Extracted PDF text is stored in:

```text
../../extracted-text/
```

Screenshot for the report is stored in:

```text
screenshots/dashboard.png
```

## Run Locally

```bash
npm install
npm run dev
```

Open the URL shown by Vite, usually:

```text
http://127.0.0.1:5173/
```

## Build

```bash
npm run build
```

## Verification Completed

```bash
npm run lint
npm run build
```

Both completed successfully with 0 lint errors and a successful production build.
