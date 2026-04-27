import os
import datetime

try:
    import F
    input()
    import S
except:
    if os.path.exists("token_drive_v3.pickle"):
        os.remove("token_drive_v3.pickle")
    if os.path.exists("token_sheets_v4.pickle"):
        os.remove("token_sheets_v4.pickle")
    print("ربط google drive api")
    import F
    print("ربط google sheets api")
    input()
    import S

file = open('Documentation of the process.txt', 'a')

department_id = ['biomedical','communication','computer','mechanics','power']

bio = {
    'main_folder': '1lz_PQBTodxfOEPy-ui3V_5eWS9xTlUGyoHpC5B4HBPBfi2p3vDIBcJGUnaHD2m7zcgiCZfSr',
    'courses_folders': ['1jzuvpPLeR54U30S57-7tRClL1KKF2sNL', #Math 3
                        '1T19UeHIEpP_yOTVOqcQcvJq80KTan9yM', #Thermodynamics
                        '1mKnWkmK8E6mWEFgC-qmWCd_MaAbiqbjZ', #Chemical engineering
                        '1FPlBYUrJDXLoME36rkQ4J1xqWs6FXBsY', #Human physiology and biology
                        '1ZxK4EltQp8lNSEWHLUfjSYAgysAuuvyL', #Electrical circuits
                        '1q0jY6F7P92plzuOnaJ3qDli8NZsAicS8'], #Technical reports
    'Number of contributions': 0
}

comm = {
    'main_folder': '1KhHNA_KWc0kNnkve6jJPvTzWJRFq23eUGiox2oIkOtxiPmg5iJjG-dfnBiW7V7av0tKG-EPH',
    'courses_folders': ['16h8-3qAyz787ThXxocW7PGSV9H3NAMYG', #Engineering Mathematics 3
                        '1aBH_DYNIsv_gJ1wlu4VAMkPrCZ17Pyt2', #Electronic workshops
                        '149DLNa89j6lheKz21bRphxJKXZlSkoiu', #Electrical circuit analysis
                        '1oF-N50VmiZPyaaBnU9WtFzODYeOX8FkT', #Labor Law
                        '1Yz8pDL5hRAOsaMVjOCvG2w5CnA3Tf-l7', #Electronic devices
                        '1iWPxM0iYyvcZfRN0YSJIPGQJD3sKFrOo'], #Signals and Systems
    'Number of contributions': 0
}

comp = {
    'main_folder': '1xxqpED13kz5lL1gUeaa3WW4NyoAgdy3zyl_NGZzLGSKgWXxD63j6koMEbRb3bxHPevK_7p4X',
    'courses_folders': ['1PKln5x4fkWvwnZm00Mu0_TA8bJeytVja', #Math 3
                        '1I2qAcE2gDv2-V_Uu8rYzSGDjgaYFDIuj', #Discrete math
                        '1WhIv6yDckT9fmlFdxTLvGRio9_qBJSH2', #Solid state
                        '1nTcBU1wgHVASDB2dBBgrvar2Cca_Oxy_', #programing
                        '1BiD1Fzm8wplj1VpPj3h_E3ANa9QYDsQi', #circuits
                        '1LAz60OHdbel6n07KsZym-verDsJ_SMWV'], #technical writing
    'Number of contributions': 0
}

mech = {
    'main_folder': '16c_tKIkaMJjfYao1kNYZohiGj3G0vlRdbJ3gguWyEh5prtWFwuVMwvB2Ob14gx98JS3NcqnX',
    'courses_folders': ['1-VYs9bIhBkCwCVk8nImMar83mdy4sXDl', #Math 3
                        '1-_M3fV59wCNo04Zc-Eyf_djWkSNirROL', #Production (casting)
                        '1su7jiphxWAQlZaOv1ZL7cH0PSWM_BVjt' #Production (welding)
                        '1-IFtsSNtg11UxC4GEbei2sEvhO9MmTob', #Electrical Engineering
                        '1-_PSfbZ5_W1xXDG4X18PKSUpkNSBvsN4', #Technical Reports
                        '1-XFmLWjvi-AzkIgBc-Z6Xlx9XpZPca9u'], #Mechanical Drawing
    'Number of contributions': 0
}

pow = {
    'main_folder': '1Daqb64Ef-Q2YMZd51AR9SGTwVX5yzlgaYC_OtLd600DDUbSF37To1nJFrq6Dt-k3vojHsa6P',
    'courses_folders': ['1480KVwUwhnwughb9Ljh2unPPy37ajo2C', #Math 3
                        '13g1-Nu0jTK7DwaEL048txjfE-umC-jwl', #Electromagnetic
                        '13kBwOWC0n8I26udYqh73TkLkfX96-YCn', #Engineering Materials
                        '14LIJnGoQQwOXzHm2qbB7UFOAGcpkg61M', #Programming
                        '14RQ_j48LNpDl7NgULhvTNaH4R5k5BI4G', #Professional legislation
                        '13gv5xWKy4Ng1lkMVCX71BTusz4KOroXP'], #Engineering Economics
    'Number of contributions': 0
}

courses_data = [bio, comm, comp, mech, pow]

def fire():
    with open('Starting data.txt', 'r') as datafile:
        line = int(datafile.read().strip())

    print(line)
    for row in range(line + 1, S.get_row_count(S.sheet_id, S.sheet_name) + 1):
        folder_id_ = ''
        reading = S.read_row(S.sheet_id,S.sheet_name, row)
        s = S.format_name(reading, row)
        if s[0] > 1:
            code_name = 1 #new line
            folder_id_ = F.creat_folder(s[1],courses_data[int(F.split_text(s[1])[0])]['main_folder'])
            for filee in reading[6].split(', '):
                F.move_file(filee.split("id=")[1].split("&")[0],folder_id_)
                F.rename_file(filee.split("id=")[1].split("&")[0],str(code_name)) #new line
                code_name = code_name + 1 #new line


    for course in courses_data:
        main_folder_data = F.files_data_in_the_folder(course['main_folder'])
        if main_folder_data:
            for k in main_folder_data:
                cut = F.split_text(k[0])
                course_id = cut[1]
                chapter = cut[2]
                student_name = cut[4]
                name = student_name
                ICFE = False     #Ischapterfolderexist?
                main_receiver = F.files_data_in_the_folder(course['courses_folders'][int(course_id)])
                sup_receiver = None
                for i in main_receiver:
                    if i[0] == f"lecture{chapter}": #changes occared
                        sup_receiver = i[1]
                        ICFE = True
                        break

                if not ICFE:
                    sup_receiver = F.creat_folder(f'lecture{chapter}',course['courses_folders'][int(course_id[0])]) #changes occared

                F.rename_file(k[1],name)

                F.move_file(k[1], sup_receiver)

                course['Number of contributions'] = course['Number of contributions'] + 1
        else:
            print(f"nothing to move in {department_id[courses_data.index(course)]}")

    line = str(S.get_row_count(S.sheet_id,S.sheet_name)) #رقم العملية

    with open('Starting data.txt', 'w') as datafile:
        datafile.writelines(line)

    file.write('\n===============================================================\n'
               f'Runtime: {datetime.datetime.now()}\n'
               'The system worked without any logical or other errors.\n'
               f'Number of Biomedical Students\' Contributions:    {courses_data[0]['Number of contributions']}\n'
               f'Number of communication Students\' Contributions: {courses_data[1]['Number of contributions']}\n'
               f'Number of computer Students\' Contributions:      {courses_data[2]['Number of contributions']}\n'
               f'Number of Mechanics Students\' Contributions:     {courses_data[3]['Number of contributions']}\n'
               f'Number of power Students\' Contributions:         {courses_data[4]['Number of contributions']}\n'
               '===============================================================\n')
    datafile.close()


fire()