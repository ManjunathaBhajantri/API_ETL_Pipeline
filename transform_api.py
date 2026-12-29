import logging

def transform_users(users):

    if users is None:

        logging.error("Transformation Is Failed.")
        return None
    else:

        valid_users = []
        rejected_users = []

        for user in users:
            reasons = []

            user_id = user.get("id")

            name = user.get("name")

            username = user.get("username")

            email = user.get("email")

            address = user.get("address")
            if isinstance(address, dict):
                city = address.get("city")
            else:
                city = None

            if not isinstance(user_id,int) or user_id <= 0:
                reasons.append("Invalid User ID")

            if not isinstance(name,str) or not name.strip():
                reasons.append("Missing OR Invalid Name.")
            else:
                name = name.strip().title()

            if not isinstance(username,str) or not username.strip():
                reasons.append("Missing OR Invalid Username.")
            else:
                username = username.strip()

            if not isinstance(email,str) or not email.strip():
                reasons.append("Missing or Invalid Email.")
            else:
                email = email.strip()

            if not isinstance(city,str) or not city.strip():
                reasons.append("Missing Or Invalid City.")
            else:
                city = city.strip()
            
            if reasons:
                rejected_users.append({
                    "users" : user,
                    "reason" : reasons
                })
            else:
                valid_users.append({
                    "user_id" : user_id,
                    "name" : name,
                    "username" : username,
                    "email" : email,
                    "city" : city
                })
    
    return valid_users , rejected_users