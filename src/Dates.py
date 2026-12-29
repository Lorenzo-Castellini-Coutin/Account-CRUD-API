from datetime import datetime, timedelta
from pytz import timezone

def expiration_time_gmt():
    current_gmt_time = datetime.utcnow()
    
    session_expiration_gmt = current_gmt_time + timedelta(minutes = 1)

    return session_expiration_gmt

