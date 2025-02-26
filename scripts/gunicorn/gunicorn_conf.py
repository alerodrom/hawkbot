from src.hawkbot import settings

bind = "0.0.0.0:8000"

workers = 3

# Timeout
timeout = 300

# Process Naming
proc_name = "hawkbot"

# Logging
capture_output = True
logconfig_dict = settings.LOGGING
