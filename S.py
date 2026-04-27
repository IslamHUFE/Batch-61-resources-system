import os
from Google import Create_Service
import F

CLIENT_SECRET_FILE = 'credentials.json'
API_NAME = 'sheets'
API_VERSION = 'v4'
SCOPES = ['https://www.googleapis.com/auth/drive']

service = Create_Service(CLIENT_SECRET_FILE,API_NAME,API_VERSION,SCOPES)

sheet_id = '10cG9cS4-qUqzV4hhqUTwuJW5SU0vicBQ8IEG3oDtJE8'
sheet_name = "DATA"


def remove_empty_strings(input_list):
    return [item for item in input_list if item]


def read_row(sheet_id, sheet_range, row_number):
    row_range = f"{sheet_range}!{row_number}:{row_number}"
    result = service.spreadsheets().values().get(spreadsheetId=sheet_id, range=row_range).execute()
    row_values = result.get('values', [])

    if not row_values:
        print('No data found.')
    else:
        return remove_empty_strings(row_values[0])


def extract_file_id_from_url(drive_url):
    if "id=" in drive_url:
        return drive_url.split("id=")[1].split("&")[0]
    elif "/d/" in drive_url:
        return drive_url.split("/d/")[1].split("/")[0]
    else:
        return None


def format_name(row,row_id):
    a = 0
    department_id = ''
    course_id = ''
    chapter = row[5]
    url_id = row[6].split(', ')
    for i in range(len(url_id)):
        url_id[i] = url_id[i].split("id=")[1].split("&")[0]

    name = row[2]

    match row[3]:
        case 'Biomedical Engineering':
            department_id = '0'
        case 'Electronics and Communications Engineering':
            department_id = '1'
        case 'Computer and Systems Engineering':
            department_id = '2'
        case 'mechanical engineering':
            department_id = '3'
        case 'Electrical power engineering':
            department_id = '4'

    match row[4]:
        case 'Math 3'|'Engineering Mathematics 3':
            course_id = '0',
        case 'Thermodynamics'|'Electronic workshops'|'Discrete math'|'Production (casting)'|'Electromagnetic':
            course_id = '1',
        case 'Chemical engineering'|'Electrical circuit analysis'|'Solid state'|'Production (welding)'|'Engineering Materials':
            course_id = '2',
        case 'Human physiology and biology'|'Labor Law'|'programing'|'Electrical Engineering'|'Programming':
            course_id = '3',
        case 'Electrical circuits'|'Electronic devices'|'circuits'|'Technical Writing'|'Professional legislation':
            course_id = '4',
        case 'Technical reports'|'Signals and Systems'|'Mechanical Drawing'|'Engineering Economics':
            course_id = '5'
    for j in range(len(url_id)):
        F.rename_file(url_id[j],f'{department_id},{course_id[0]},{chapter},{row_id}.{name}')
        a = a + 1
    return [a,f'{department_id},{course_id[0]},{chapter},{row_id}.{name}']


def get_row_count(spreadsheet_id, range_name):
    sheet_data = service.spreadsheets().values().get(spreadsheetId=spreadsheet_id, range=range_name).execute()
    rows = sheet_data.get('values', [])
    return len(rows)