# Import logger
import logging

# Logging Configuration
logging.basicConfig(
    filename = 'Airbnb_Analysis_logs.log',
    level = logging.INFO,
    format = '%(asctime)s-%(levelname)s-%(message)s',
    filemode='w'
)
