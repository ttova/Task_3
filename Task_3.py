file_name = ['1.txt', '2.txt', '3.txt']
# def file_info():


def get_file_info(file_name):
    with open(file_name, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        

    file_info = {
        'file_name': file_name,
        'line_count': len(lines),
        'content': lines
    }

    return file_info


def merge_files(file_names, result_file):
    files_info = []

    for file_name in file_names:
        file_info = get_file_info(file_name)
        files_info.append(file_info)

    quantity_lines = file_info['line_count']
    key = file_info.keys()
    files_info_sorted = files_info.sort(quantity_lines)

    with open(result_file, 'w', encoding='utf-8') as f:
    for file_info in files_info:
        file.write(file_info['file_name'] + '\n')
        file.write(str(file_info['line_count']) + '\n')

        for line in file_info['content']:
            f.write(line)

    with open(result_file) as f:
        data = f.read()
        print(data)