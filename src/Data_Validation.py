import re

#These codes will be used to return certain jsonifies in the controller

error_code_length = 1
error_code_type = 2
error_code_validation = 3
error_code_messageid = 4
error_code_userid = 5
success_code = 100


def validate_user(user_data):
    pattern_phone_num = r'^\d+$' 
    pattern_name = r"^[a-zA-Z\-']+$"
    pattern_date = r'^(19|20)\d\d-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])$'
    pattern_email = r'^[^@]+@[^@]+\.[^@]+$'

    phone_valid = re.match(pattern_phone_num, user_data['phone'])
    firstname_valid = re.match(pattern_name, user_data['firstname'])
    lastname_valid = re.match(pattern_name,user_data['lastname'])
    email_valid = re.match(pattern_email, user_data['email'])
    date_valid = re.match(pattern_date, user_data['birthdate'])

    if phone_valid and firstname_valid and lastname_valid and email_valid and date_valid and user_data['premium'] is True or user_data['premium'] is False:
        
        if all(isinstance(data, str) for data in (user_data['firstname'], user_data['lastname'], user_data['birthdate'], user_data['gender'], user_data['phone'], 
                                                user_data['email'], user_data['password'])):
            
            if len(user_data['firstname']) <= 20 and len(user_data['lastname']) <= 20:
        
                if len(user_data['email']) <= 120 and len(user_data['phone']) <= 16:
                    return success_code, 'Success'
                
                else:
                    return error_code_length, 'One or more of the user-supplied data execeeded the maximum length supported.'

            else:
                return error_code_length, 'One or more of the user-supplied data execeeded the maximum length supported.'
        
        else:
            return error_code_type, 'One or more of the user-supplied are of invalid/unsupported type.'

    else:
        return error_code_validation, 'One or more of the user-supplied credentials are incorrect/inaccurate.'
 
    
def validate_login(user_data):
    pattern_name = r"^[a-zA-Z\-']+$"
    pattern_email = r'^[^@]+@[^@]+\.[^@]+$'
    
    if all(isinstance(data, str) for data in (user_data['firstname'], user_data['lastname'], user_data['email'], user_data['password'])):
        
        if len(user_data['firstname']) <= 20 and len(user_data['lastname']) <= 20:
            
            if len(user_data['email']) <= 120:

                if re.match(pattern_name, (user_data['firstname'])) and re.match(pattern_name, user_data['lastname']) and re.match(pattern_email, user_data['email']):
                    return success_code, 'Success'
            
                else:
                    return error_code_validation, 'One or more of the user-supplied credentials are incorrect/inaccurate.'
            else:
                return error_code_length, 'One or more of the user-supplied data execeeded the maximum length supported.'
        
        else:
            return error_code_length, 'One or more of the user-supplied data execeeded the maximum length supported.'
    
    else:
       return error_code_type, 'One or more of the user-supplied are of invalid/unsupported type.'
    

def validate_new_messages(message):
    if all(isinstance(data, int) for data in (message['sender_user_id'], message['recipient_user_id'])):

        if len(message['subject']) <= 20 and len(message['body']) <=120:
            return success_code, 'Success'
        
        else:
            return error_code_length, 'One or more of the user-supplied data execeeded the maximum length supported.'
    
    else:
        return error_code_type, 'One or more of the user-supplied are of invalid/unsupported type.'

