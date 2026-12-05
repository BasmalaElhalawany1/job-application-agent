# Job Application Agent

A Python-based agent that helps users track their job applications using natural language commands, custom tools, and JSON file storage.

## Features

- **Add Applications:** Add a company and the job role you're applying for.
- **Update Status:** Change the status of an application.
- **List Applications:** View all saved job applications.
- **Summary:** Count applications by their current status.
- **Persistent Storage:** Save application data locally using JSON.
- **Case-Insensitive Search:** Find companies regardless of uppercase or lowercase letters.

## Technologies Used

- Python
- Object-Oriented Programming (OOP)
- JSON
- Regular Expressions (re)
- File Handling

## Project Structure

```text
job-application-agent/
│
├── job_agent.py
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/BasmalaElhalawany1/job-application-agent.git
```

### 2. Navigate to the project directory

```bash
cd job-application-agent
```

### 3. Run the application

```bash
python job_agent.py
```

## Available Commands

| Command | Description |
|---|---|
| `add COMPANY as ROLE` | Add a new application |
| `set COMPANY to STATUS` | Update application status |
| `list` | Display all applications |
| `summary` | Show application statistics |
| `quit` | Exit the application |

## Supported Application Statuses

- `applied`
- `interview`
- `offer`
- `rejected`

## Example Usage

```text
Job Application Agent. Type 'quit' to exit.

> add Google as Backend Developer
Added: Google | Backend Developer | applied

> set Google to interview
Updated: Google | Backend Developer | interview

> list
Google | Backend Developer | interview

> summary
{'applied': 0, 'interview': 1, 'offer': 0, 'rejected': 0}

> quit
```

## Data Storage

Application data is stored in a local `applications.json` file.

The file is automatically created when the first application is added and updated whenever application data changes.

## Future Improvements

- Add application deletion.
- Support more flexible natural language commands.
- Add a graphical user interface (GUI).
- Improve input validation and error handling.

---

**Author:** Basmala Elhalawany
