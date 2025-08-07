def validemail(email) :
# if email.strip() and email.split() and 
    
        if "@" in email and "." in email :
            new_list = email.split("@")
            try:
                if  not new_list[0]  or  '.' == new_list[1][-1] or '@' == new_list[1][-1]  or  '.' == new_list[1][0] :
                    return False
                else:
                    print("valid email")
                    return True
                   
            except ValueError : return False
            except IndexError :return False
            except SyntaxError : return False
                
                
        # elif '.' == new_list[1][-1] and '@' == new_list[1][-1] :
        #     print("invalid e8mail")
        #     return False
        # elif  '.' == new_list[1][0]  :
        #     print("invalid email")
        #     return False
        # else :       
        #     print ("valid email")
        #     return True
        

        # emails = [
#     "ali@gmail.com",
#     "sara@yahoo.com",
#     "mohamed@outlook.com",
#     "noha@iti.gov.eg"
#     ]
# validmails = list(filter(validemail,emails))
# print(validmails)

trial_num = 5
for i in range(trial_num) :
    print(f"this is ur {i+1} out of {trial_num} chance honey")
    ur_email = input("Enter ur Email please : ")
    if validemail(ur_email):
        break
else :
    raise "if u would like to be scammer please reach us out we almost here to learn"
    