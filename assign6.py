"""
ASSIGNMENT

Enable a teacher to input the first name and surname  of a student 
Then allow the teacher to input the grades of the students showing the total and average as:
print(f'{fullName} grade is: {grd}')

"""





nam = input('eneter name: ')
sNam = input('enter surname: ')
fNam = nam + ' ' + sNam

def student():
    french = int(input('enter score in french: '))
    computer = int(input('enter score in computer: '))
    economics = int(input('enter score in economics: '))
    accounts = int(input('enter score in accounts: '))
    commerce = int(input('enter score in commerce: '))

    tot = french + computer + economics + accounts + commerce
    print(f'student total is: {tot}')
    ave = tot // 5
    print(f'student grade is: {ave}')
    return ave

stud = student()
print(f'{fNam} score is: {stud}')



