import csv

file_path = 'data/country.csv'

with open(file_path, encoding='utf8') as f:
    csv_reader = csv.reader(f, delimiter=',')

#     # next() function skips current line and goes to next 
    next(csv_reader)

#     # basic printing of all rows/records
    for line in csv_reader:
        print(line)


    with open(file_path, encoding='utf8') as f:
        csv_reader = csv.reader(f, delimiter=',')
    # access the index number / get access to the headers
    # for each row get row number row line data
    for line_no, line in enumerate(csv_reader, 1):
        if line_no == 1:
            print("Header:")
            print(line)
            print('Date:')
        else: # just print the darn line
            print(line)

with open(file_path, encoding='utf8') as f:
    csv_reader = csv.DictReader(f)
    
    next(csv_reader)

    for dict in csv_reader:
        print(f'The area of {dict['name']} is {dict['area']} kms')
        print(dict)
    
# Opening as dictionary but with custom field names
field_name = ['Country Name', 'Area', 'Code2', 'Code3']

with open(file_path, encoding='utf8') as f:
    csv_reader = csv.DictReader(f, field_name)

    for dict in csv_reader:
        print(dict)
