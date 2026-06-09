class FiltersNeutron:
    
    """
    It's filters for SniffNeutron (attribute: filters).
    """
    
    # === FILTERS FOR SERVICE === #
    FILTER_SERVICE_HTTP = 'tcp port 80'
    FILTER_SERVICE_HTTPS = 'tcp port 443'
    FILTER_SERVICE_DNS = 'tcp port 53'
    FILTER_SERVICE_SSH = 'tcp port 22'
    FILTER_SERVICE_FTP_DATA = 'tcp port 20'
    FILTER_SERVICE_FTP_MANAGEMENT = 'tcp port 21'
    FILTER_SERVICE_POP3 = 'tcp port 110'
    FILTER_SERVICE_SMTP = 'tcp port 25'
    FILTER_SERVICE_IMAP = 'tcp port 143'
    FILTER_SERVICE_DHCP_SERVER = 'tcp port 67'
    FILTER_SERVICE_DHCP_CLIENT = 'tcp port 68'
    FILTER_SERVICE_SOCKS = 'tcp port 1080'
    FILTER_SERVICE_OPENVPN = 'tcp port 1194'
    FILTER_SERVICE_TELNET = 'tcp port 23'
    FILTER_SERVICE_POSTGRESQL = 'tcp port 543'
    FILTER_SERVICE_MSSQL = 'tcp port 1433'
    FILTER_SERVICE_MSSQL_MONITORING = 'tcp port 1434'
    FILTER_SERVICE_ORACLE = 'tcp port 1521'
    FILTER_SERVICE_ORIENTDB = 'tcp port 2424'
    FILTER_SERVICE_MONGODB = 'tcp port 27017'
    FILTER_SERVICE_MONGODB_WEB = 'tcp port 28017'
    FILTER_SERVICE_MYSQL = 'tcp port 28017'
    FILTER_SERVICE_COUCHDB = 'tcp port 5984'
    FILTER_SERVICE_INFLUXDB = 'tcp port 8086'
    FILTER_SERVICE_MQTT_SSL = 'tcp port 8883'
    FILTER_SERVICE_GIT = 'tcp port 9418'
    FILTER_SERVICE_BITCOIN = 'tcp port 8883'