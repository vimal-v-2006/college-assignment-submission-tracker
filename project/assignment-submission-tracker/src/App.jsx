import { useEffect, useMemo, useState } from 'react'
import './App.css'

const initialAssignments = [
  {
    id: 1,
    title: 'React Components Worksheet',
    subject: 'Frontend Development',
    dueDate: '2026-06-28',
    status: 'Submitted',
  },
  {
    id: 2,
    title: 'JavaScript ES6 Practice',
    subject: 'JavaScript',
    dueDate: '2026-06-24',
    status: 'Pending',
  },
  {
    id: 3,
    title: 'Database ER Diagram',
    subject: 'DBMS',
    dueDate: '2026-06-20',
    status: 'Late',
  },
]

const emptyForm = {
  title: '',
  subject: '',
  dueDate: '',
  status: 'Pending',
}

const statusOptions = ['Pending', 'Submitted', 'Late']

function getToday() {
  return new Date().toISOString().slice(0, 10)
}

function normalizeAssignment(assignment) {
  if (assignment.status === 'Pending' && assignment.dueDate < getToday()) {
    return { ...assignment, status: 'Late' }
  }

  return assignment
}

function App() {
  const [assignments, setAssignments] = useState(() => {
    const savedAssignments = localStorage.getItem('college-assignment-tracker')
    return savedAssignments ? JSON.parse(savedAssignments) : initialAssignments
  })
  const [form, setForm] = useState(emptyForm)
  const [subjectFilter, setSubjectFilter] = useState('All')

  useEffect(() => {
    localStorage.setItem('college-assignment-tracker', JSON.stringify(assignments))
  }, [assignments])

  const normalizedAssignments = useMemo(
    () => assignments.map(normalizeAssignment),
    [assignments],
  )

  const subjects = useMemo(() => {
    const uniqueSubjects = normalizedAssignments.map((assignment) => assignment.subject)
    return ['All', ...new Set(uniqueSubjects)]
  }, [normalizedAssignments])

  const filteredAssignments = useMemo(() => {
    if (subjectFilter === 'All') return normalizedAssignments
    return normalizedAssignments.filter(
      (assignment) => assignment.subject === subjectFilter,
    )
  }, [normalizedAssignments, subjectFilter])

  const summary = useMemo(() => {
    return normalizedAssignments.reduce(
      (counts, assignment) => ({
        ...counts,
        [assignment.status]: counts[assignment.status] + 1,
      }),
      { Submitted: 0, Pending: 0, Late: 0 },
    )
  }, [normalizedAssignments])

  const handleInputChange = (event) => {
    const { name, value } = event.target
    setForm((currentForm) => ({ ...currentForm, [name]: value }))
  }

  const handleSubmit = (event) => {
    event.preventDefault()

    const newAssignment = normalizeAssignment({
      id: Date.now(),
      title: form.title.trim(),
      subject: form.subject.trim(),
      dueDate: form.dueDate,
      status: form.status,
    })

    if (!newAssignment.title || !newAssignment.subject || !newAssignment.dueDate) {
      return
    }

    setAssignments((currentAssignments) => [newAssignment, ...currentAssignments])
    setForm(emptyForm)
  }

  const updateStatus = (id, status) => {
    setAssignments((currentAssignments) =>
      currentAssignments.map((assignment) =>
        assignment.id === id ? { ...assignment, status } : assignment,
      ),
    )
  }

  const deleteAssignment = (id) => {
    setAssignments((currentAssignments) =>
      currentAssignments.filter((assignment) => assignment.id !== id),
    )
  }

  const resetDemoData = () => {
    setAssignments(initialAssignments)
    setSubjectFilter('All')
  }

  return (
    <main className="app-shell">
      <section className="hero-card">
        <div>
          <p className="eyebrow">React Internship Project</p>
          <h1>College Assignment Submission Tracker</h1>
          <p className="hero-text">
            A department dashboard for adding assignments, tracking submission
            status, filtering subject-wise records, and viewing submitted,
            pending, and late assignment counts.
          </p>
        </div>
        <div className="hero-badge">
          <span>{normalizedAssignments.length}</span>
          <small>Total Assignments</small>
        </div>
      </section>

      <section className="summary-grid" aria-label="Dashboard summary">
        <article className="summary-card submitted">
          <span>{summary.Submitted}</span>
          <p>Submitted</p>
        </article>
        <article className="summary-card pending">
          <span>{summary.Pending}</span>
          <p>Pending</p>
        </article>
        <article className="summary-card late">
          <span>{summary.Late}</span>
          <p>Late</p>
        </article>
      </section>

      <section className="content-grid">
        <form className="panel assignment-form" onSubmit={handleSubmit}>
          <div className="panel-heading">
            <h2>Add Assignment</h2>
            <p>Enter assignment details and initial submission status.</p>
          </div>

          <label>
            Assignment Title
            <input
              name="title"
              onChange={handleInputChange}
              placeholder="Example: React Hooks Activity"
              type="text"
              value={form.title}
            />
          </label>

          <label>
            Subject
            <input
              name="subject"
              onChange={handleInputChange}
              placeholder="Example: Frontend Development"
              type="text"
              value={form.subject}
            />
          </label>

          <label>
            Due Date
            <input
              name="dueDate"
              onChange={handleInputChange}
              type="date"
              value={form.dueDate}
            />
          </label>

          <label>
            Submission Status
            <select name="status" onChange={handleInputChange} value={form.status}>
              {statusOptions.map((status) => (
                <option key={status} value={status}>
                  {status}
                </option>
              ))}
            </select>
          </label>

          <button className="primary-button" type="submit">
            Add Assignment
          </button>
        </form>

        <section className="panel tracker-panel">
          <div className="panel-heading tracker-heading">
            <div>
              <h2>Assignment Dashboard</h2>
              <p>Filter by subject and update each student assignment status.</p>
            </div>
            <button className="ghost-button" onClick={resetDemoData} type="button">
              Reset demo data
            </button>
          </div>

          <div className="filter-row">
            <label>
              Filter Subject
              <select
                onChange={(event) => setSubjectFilter(event.target.value)}
                value={subjectFilter}
              >
                {subjects.map((subject) => (
                  <option key={subject} value={subject}>
                    {subject}
                  </option>
                ))}
              </select>
            </label>
          </div>

          <div className="assignment-list">
            {filteredAssignments.map((assignment) => (
              <article className="assignment-item" key={assignment.id}>
                <div>
                  <h3>{assignment.title}</h3>
                  <p>{assignment.subject}</p>
                  <small>Due date: {assignment.dueDate}</small>
                </div>
                <div className="assignment-actions">
                  <select
                    className={`status-pill ${assignment.status.toLowerCase()}`}
                    onChange={(event) => updateStatus(assignment.id, event.target.value)}
                    value={assignment.status}
                  >
                    {statusOptions.map((status) => (
                      <option key={status} value={status}>
                        {status}
                      </option>
                    ))}
                  </select>
                  <button
                    className="delete-button"
                    onClick={() => deleteAssignment(assignment.id)}
                    type="button"
                  >
                    Delete
                  </button>
                </div>
              </article>
            ))}

            {filteredAssignments.length === 0 && (
              <div className="empty-state">
                <h3>No assignments found</h3>
                <p>Add a new assignment or change the selected subject filter.</p>
              </div>
            )}
          </div>
        </section>
      </section>
    </main>
  )
}

export default App
