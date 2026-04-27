from Google import Create_Service

CLIENT_SECRET_FILE = 'credentials.json'
API_NAME = 'drive'
API_VERSION = 'v3'
SCOPES = ['https://www.googleapis.com/auth/drive']

service = Create_Service(CLIENT_SECRET_FILE,API_NAME,API_VERSION,SCOPES)


def creat_folder(name,parents_id):
    new_folder = {
        'name': name,
        'mimeType': 'application/vnd.google-apps.folder',
        'parents': [parents_id]
    }
    folder = service.files().create(body=new_folder).execute()
    return folder.get('id')

def move_file(file_id, new_folder_id):
    file = service.files().get(fileId=file_id, fields='parents').execute()
    previous_parents = ",".join(file.get('parents'))

    service.files().update(
        fileId=file_id,
        addParents=new_folder_id,
        removeParents=previous_parents,
        fields='id, parents'
    ).execute()


def files_data_in_the_folder(folder_id):
    query = f"'{folder_id}' in parents and trashed = false"
    response = service.files().list(q=query, fields='files(id, name)').execute()
    files = response.get('files', [])

    file_list = []
    for file in files:
        file_list.append((file['name'], file['id']))

    return file_list


def rename_file(file_id, new_name):
    updated_file = service.files().update(
        fileId=file_id,
        body={'name': new_name}
    ).execute()

    return updated_file


def split_text(text):
    parts = text.split(',')
    ids = parts[3:]
    student_name = ids[-1].split('.')[1]
    id = ids[0].split('.')[0]
    return [parts[0], parts[1], parts[2], id, student_name]

"""
def find_duplicates(lst):
    list_temp = sorted(lst, key=lambda x: x[0])

    duplicates = []
    checked = set()

    for i, item in enumerate(list_temp):
        if item[0] not in checked:
            temp_ids = [item[1]]
            isduplicated = False

            for j in range(i + 1, len(list_temp)):
                if item[0] == list_temp[j][0]:
                    temp_ids.append(list_temp[j][1])
                    isduplicated = True

            if isduplicated:
                duplicates.append({'name': item[0], 'ids': temp_ids})
            checked.add(item[0])

    return duplicates
"""