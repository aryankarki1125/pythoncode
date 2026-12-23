course = 'Python for beginners'
print(len(course))  
print(course.upper())
print(course.lower())
print(course.replace('beginners','absolute beginners')) #Capital sensitive
msg = input('anything: ').lower()
an = input('what to find: ')
if msg== 'yes':                                         #Capital sensitive
   print(course.find(an))