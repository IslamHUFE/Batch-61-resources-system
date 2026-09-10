# Batch 61 Resources System

An automation system for organizing and managing academic resources submitted by students of **Batch 61**.

The project connects **Google Sheets** with **Google Drive** to process submitted resources, identify their department, course, chapter, and contributor, then automatically organize the files into the appropriate Drive folders.

## Overview

The system was built to reduce the manual work required to collect and organize course resources shared by students.

The workflow is centered around a Google Form / Google Sheets submission process:

1. A student submits academic resources through the resource-submission workflow.
2. The submission is recorded in a Google Sheet.
3. The Python system reads the new row from the sheet.
4. Submitted Google Drive files are identified and renamed using a structured naming scheme.
5. A contributor folder is created when necessary.
6. Files are moved into the appropriate department and course structure.
7. Files are finally organized under the corresponding lecture/chapter folder.
8. The system records execution information and contribution counts in `Documentation of the process.txt`.

## Repository Structure

| File / Directory | Purpose |
| --- | --- |
| `el_code_el_khateer.py` | Main automation script and workflow controller. |
| `S.py` | Google Sheets operations, submission parsing, and resource naming. |
| `F.py` | Google Drive operations such as creating folders, moving files, renaming files, and reading folder contents. |
| `Google.py` | Google API authentication and service creation. |
| `Documentation of the process.txt` | Execution log containing runtime information and contribution statistics. |
| `إزاى بتتنقل الملفات لمكانها فى الدرايف.pdf` | Documentation explaining how submitted files are transferred and organized in Google Drive. |
| `test/` | Test / experimental files used during development. |
| `test2/` | Additional test / experimental files. |

## Supported Departments

The current system is configured for five departments:

- Biomedical Engineering
- Electronics and Communications Engineering
- Computer and Systems Engineering
- Mechanical Engineering
- Electrical Power Engineering

Each department has its own main Google Drive folder and a predefined set of course folders. The automation uses department and course mappings to determine where each contribution belongs.

## Resource Organization

Resources are initially associated with submission information from Google Sheets. The system extracts information such as:

- Department
- Course
- Lecture / chapter
- Student name
- Google Drive file IDs

Files are temporarily given a structured name containing the department, course, chapter, submission row, and contributor. After the appropriate destination is determined, the file is renamed to the contributor's name and moved into the corresponding lecture folder.

This makes the final Drive structure easier for students to navigate while keeping the automated processing information separate from the final resource presentation.

## Google APIs

The project uses the following Google APIs through Python client libraries:

- **Google Drive API** — creating folders, listing files, moving files, and renaming files.
- **Google Sheets API** — reading submitted resource data from the spreadsheet.
- **Google OAuth 2.0** — authenticating the application and storing refreshed credentials locally.

Authentication is handled by `Google.py`, which creates the required API service and stores OAuth tokens in local `.pickle` files.

## Requirements

- Python 3.10+ recommended
- A Google Cloud project with the required APIs enabled
- OAuth 2.0 Desktop application credentials
- Access to the Google Drive folders used by the system
- Access to the Google Sheet containing the submissions

Install the Python dependencies with:

```bash
pip install google-api-python-client google-auth google-auth-oauthlib google-auth-httplib2
```

## Configuration

The application expects an OAuth client credentials file named:

```text
credentials.json
```

Place it in the project directory before running the system.

> **Security:** `credentials.json` and generated OAuth token files contain sensitive authentication information. Do **not** commit them to GitHub. Add them to `.gitignore` before using your own credentials.

The Google Sheet ID, sheet name, department folders, and course folders are currently configured directly in the Python source files. If you deploy the system for another batch or academic structure, these values should be changed to match the new Google Drive and Google Sheets setup.

## Running the System

The main workflow is started with:

```bash
python el_code_el_khateer.py
```

The program keeps track of the last processed spreadsheet row using `Starting data.txt`, allowing subsequent executions to continue from the latest processed submission instead of processing the entire sheet again.

The execution log is appended to:

```text
Documentation of the process.txt
```

## Project Status

This repository contains the implementation and development documentation of the Batch 61 resource-management system. The code was designed around the specific Google Drive and Google Sheets structure used by the batch, so some configuration values are intentionally specific to that environment.

## License

This project is licensed under the **MIT License**. See the [`LICENSE`](LICENSE) file for details.

## Author

Developed by **Islam Tarek Moawad** for organizing and automating the academic resource-sharing workflow of Batch 61.
